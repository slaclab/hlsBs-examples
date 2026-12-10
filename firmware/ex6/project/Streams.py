#-----------------------------------------------------------------------------
# Title      : hlsBs project descriptor -- ex6 (ex5 using hlsBs defaults)
#-----------------------------------------------------------------------------
# Description:
# ex6: ex5 using all defaults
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

    # -------------------------------------------------------------------------
    # ex5 combines the ex3 (#include wildcarding) and ex4 (#define value)
    # techniques in a single project. The components are the cartesian product
    # of the seed include files (Files) x the DEF_SEED values (Values) x the
    # FPGAs, demonstrating the "Final Word" claim that the component classes
    # combine in any mix:
    #     1 build x 2 seeds x 2 def_seed values x 1 FPGA = 4 components
    # -------------------------------------------------------------------------

    Product       = project.Product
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

                     Product.DefineValue (name  = 'DEF_SEED',
                                          value = '{def.value}') )

    tb_srcs  = Product.Sources (root     = code_root,
                                files    = 'src/streams/StreamsTb.cc',
                                includes = includes,
                                defines  = defines)

    syn_srcs = Product.Sources (root     = code_root,
                                files    = 'src/streams/StreamsHls.cc',
                                includes = includes,
                                defines  = None)

    build    = Product.Build   (id         = 'stream',
                                top        = 'doit',
                                tb         =  tb_srcs,
                                syn        =  syn_srcs,
                                csim_argv  = '--ntests=5',
                                cosim_argv = '--ntests=10')

    # --------------------------------------------------------------------------
    # If the Fpga id is specified as None when using the default component name,
    # it will not be used when composing the component name.  If there is more
    # than 1 Fpga, only one Fpga may have its id specfied as None, else the
    # component name will not be unique.
    # --------------------------------------------------------------------------
    fpgas    = Product.Fpga(None, 'xcku115-flvb2104-2-i', '6',  None)


    # -------------------------------------------------------------------------
    # Builds x Files(seed) x Values(def.value) x Fpgas. Every class prefix
    # ('build', 'fpga', 'seed', 'def') must be unique.
    # -------------------------------------------------------------------------
    stream_seeds = os.path.join (include_path, "seeds", "Seed*.hh")

    values       = ( Product.Value (id = 'D10', value = 10),
                     Product.Value (id = 'D20', value = 20) )

    contributors = Product.Contributors (
                           Product.CtbBuilds('build',           build),
                           Product.CtbFpgas ('fpga',            fpgas),
                           Product.CtbFiles ('seed',     stream_seeds),
                           Product.CtbValues('def',            values))

    components   = Product.Components (contributors = contributors)

    # ---------------------------------------------------------
    # Default
    # version = git.tag or git.hash_msg (if a git repo)
    #           '--None--' (if not a git repo)
    # library = None -> 'hls'
    # ---------------------------------------------------------
    package_ip   = Product.Package.Ip(name    = '{cmp.name}',
                                      vendor  = 'SLAC')

    # ---------------------------------------------------------
    # Defaulting:
    #  Package.output
    #  Vivado
    #
    # Both can be set to None or omitted
    # ---------------------------------------------------------
    return Product(project    = project,
                   components = components,
                   package    = Product.Package(ip     = package_ip))

# ------------------------------------------------------------------------------
