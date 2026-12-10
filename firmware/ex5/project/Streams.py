#-----------------------------------------------------------------------------
# Title      : hlsBs project descriptor -- ex5 (#include wildcarding +
#                                               #define values)
#-----------------------------------------------------------------------------
# Description:
# ex5: combine ex3 (#include wildcarding) and ex4 (#define values), producing
#      4 components.
#-----------------------------------------------------------------------------
# This file is part of the 'hlsBs-examples'. It is subject to
# the license terms in the LICENSE.txt file found in the top-level directory
# of this distribution and at:
#    https://confluence.slac.stanford.edu/display/ppareg/LICENSE.html.
# No part of the 'hlsBs-examples', including this file, may be
# copied, modified, propagated, or distributed except according to the terms
# contained in the LICENSE.txt file.
#-----------------------------------------------------------------------------

import os

# ------------------------------------------------------------------------------
def get_products(project):

    Product   = project.Product

    # -------------------------------------------------------------------------
    # ex5 combines the ex3 (#include wildcarding) and ex4 (#define value)
    # techniques in a single project. The components are the cartesian product
    # of the seed include files (Files) x the DEF_SEED values (Values) x the
    # FPGAs, demonstrating the "Final Word" claim that the component classes
    # combine in any mix:
    #     1 build x 2 seeds x 2 def_seed values x 1 FPGA = 4 components
    # -------------------------------------------------------------------------
    code_root     = os.path.join (project.root, '../shared')
    include_path  = os.path.join (code_root,   'include')
    includes      = Product.IncludePaths (root  = None,
                                          paths = include_path)

    # --------------------------------------------------------------------
    # Two defines are used together:
    #   STREAM_SEED - ex3-style, #include of a seed file (a relative path)
    #   DEF_SEED    - ex4-style, #define value, for an immediate seed
    # --------------------------------------------------------------------
    defines      = ( Product.IncludeFile (name     = 'STREAM_SEED',
                                          inc_path = '{seed.path}',
                                          rel_path = include_path),

                     Product.DefineValue (name     = 'DEF_SEED',
                                          value    = '{def.value}') )

    tb_srcs  = Product.Sources (root     = code_root,
                                files    = 'src/streams/StreamsTb.cc',
                                includes = includes,
                                defines  = defines)

    syn_srcs = Product.Sources (root     = code_root,
                                files    = 'src/streams/StreamsHls.cc',
                                includes = includes,
                                defines  = None)

    build    = Product.Build   (id         = 'streams',
                                top        = 'doit',
                                tb         =  tb_srcs,
                                syn        =  syn_srcs,
                                csim_argv  = '--ntests=5',
                                cosim_argv = '--ntests=10')

    fpgas    = Product.Fpga('6ns', 'xcku115-flvb2104-2-i', '6',  None)


    # -------------------------------------------------------------------------
    # Builds x Files(seed) x Values(def.seed) x Fpgas. Every class prefix
    # ('build', 'seed', 'def', 'fpga') must be unique.
    # -------------------------------------------------------------------------
    stream_seeds = os.path.join (include_path, "seeds", "Seed*.hh")

    values       = ( Product.Value ('D10', 10),
                     Product.Value ('D20', 20) )

    contributors = Product.Contributors (
                           Product.CtbBuilds('build',           build),
                           Product.CtbFpgas ('fpga',            fpgas),
                           Product.CtbFiles ('seed',     stream_seeds),
                           Product.CtbValues('def',            values))

    # -----------------------------------------------------------------------
    # The component name must be unique across every class that has more
    # than one member: here seed.name, def.id and fpga.id ('build' has a
    # single member, so build.id is constant and only adds meaning).
    #   e.g.  <workspace>/stream-Seed1-def10-6ns
    # -----------------------------------------------------------------------
    cmp_template = Product.CmpTemplate ('cmp',
                                        '{build.id}-{seed.name}-{def.id}-{fpga.id}')


    # -----------------------------------------------
    # Name the component after the configuration file
    # -----------------------------------------------
    cfg_template = Product.CfgTemplate ('cfg', '{cmp.name}')


    components   = Product.Components (contributors = contributors,
                                       cmp_template = cmp_template,
                                       cfg_template = cfg_template)

    package_ip   = Product.Package.Ip(name    = '{cfg.name}',
                                      vendor  = 'SLAC',
                                      version = '1.0.0',
                                      library = 'hls')

    package_output = Product.Package.Output(format    = 'ip_catalog',
                                            syn       = 'false')

    vivado         = Product.Vivado(flow ='syn',     syn_dcp = '1')


    return Product(project    = project,
                   components = components,
                   package    = Product.Package(ip     = package_ip,
                                                output = package_output),
                   vivado     = vivado)
# ------------------------------------------------------------------------------
