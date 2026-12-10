#-----------------------------------------------------------------------------
# Title      : hlsBs project descriptor -- ex3 (run-time include files)
#-----------------------------------------------------------------------------
# Description:
# ex3: wildcard #include of 2 seed files (Product.Files) and 2 Fpgas,
#      producing four components.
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
def get_project_root (project) :
    # Accept the default which is effectively the commented out value
    return None # os.path.split (os.path.split (__file__)[0])[0]
# ------------------------------------------------------------------------------


# ------------------------------------------------------------------------------
def  get_products_root (project) :
    # Accept the default which is effectively the commented out value
    return None # os.path.join (project.root, 'products')
# ------------------------------------------------------------------------------


# ------------------------------------------------------------------------------
def get_workspace (project) :
    # Accept the default which is effectively the commented out value
    return None # os.path.join (project.products_root, 'ws', '{vitis_version}')
# ------------------------------------------------------------------------------


# ------------------------------------------------------------------------------
def get_products (project) :

    Product       = project.Product

    code_root     = os.path.join (project.root, '../shared')
    include_path  = os.path.join (code_root,   'include')
    includes      = Product.IncludePaths (root  = None,
                                          paths = include_path)

    # --------------------------------------------
    # Define the wildcard to select the Seed files
    # -------------------------------------------
    stream_seeds = os.path.join (include_path, "seeds", "Seed*.hh")

    # --------------------------------------------
    # These are included via a special #define
    # --------------------------------------------
    defines       = Product.IncludeFile (name     = 'STREAM_SEED',
                                         inc_path = '{seed.path}',
                                         rel_path =  include_path)

    tb_srcs       = Product.Sources (root     = code_root,
                                     files    = 'src/streams/StreamsTb.cc',
                                     includes = includes,
                                     defines  = defines)

    syn_srcs      = Product.Sources (root     = code_root,
                                     files    = 'src/streams/StreamsHls.cc',
                                     includes = includes,
                                     defines  = None)

    build        = Product.Build    (id         =  'streams',
                                     top        =    'doit',
                                     tb         =   tb_srcs,
                                     syn        =  syn_srcs,
                                     csim_argv  =        "",
                                     cosim_argv =        "")

    # ------------------------------------
    # The following symbolics are exported to be used in
    # configuration and component name generation
    #     fpga.part fpga.clock and fpga.id
    # ------------------------------------
    fpgas        = [ Product.Fpga ('6ns', 'xcku115-flvb2104-2-i', '6',  None),
                     Product.Fpga ('5ns', 'xcku115-flvb2104-2-i', '5',  None)]

    # --------------------------------------------------------------------------
    # The component is constructed for the build, the seed files, and FPGAs
    # The 'build', 'seed',  and 'fpga' act as prefixes for the attributes.
    #
    # Have already encountered the FPGAs attributes
    #     fpga                - The fully Fpga class
    #     fpga.part           - The Fpga part
    #     fpga.clock          - The fpga clock
    #     fpga.uncertainty    - The fpga clock uncertainty
    #     fpga.id             - User assigned identifier
    #
    # For the files these attributes are
    #     seed.path          - Full path to the include file
    #     seed.dir           - The directory of the include file
    #     seed.name          - The file name of include file
    #     seed.ext           - The file extension of the include file
    # The 'defines' uses {seed.path} as the product parameter for the include file
    # The 'cfg_template' uses {seed.name}
    #
    # Currently all Product.Ctb<Type> prefixes must be unique.
    # -------------------------------------------------------------------------
    contributors = Product.Contributors (
                           Product.CtbBuilds ('build',  build),
                           Product.CtbFpgas  ('fpga',   fpgas),
                           Product.CtbFiles  ('seed',   stream_seeds))


    # -----------------------------------------------------------------------
    # Construct the configuration file name template to create a unique name.
    #
    # To ensure uniqueness, in general, it must contain a symbolic name
    # from each of the components classes, here Builds, Files, Fpgas.
    # The exception is if the class has only 1 member.
    #
    # In addition to being unique, it is good to select a name giving an
    # idea of what the component is all about. Here 'build.id' and 'fpga.id'
    # are specified in this file.  The 'seed.name' is taken from the file
    # name of the compile-time included files - chose wisely.
    #
    # NOTE: Text can also be included to help with clarity.
    #       B{build.id}-I{seed.name}-F{fpga.id}
    #
    #  e.g.  project.cfg_root/2024.2/BstreamA--ISeed1-F6ns.cfg
    #
    # It is more usual to name the configuration file after the component.
    # This just shows either way works.
    # -----------------------------------------------------------------------
    cfg_template = Product.CfgTemplate ('cfg',
                                        '{build.id}-{seed.name}-{fpga.id}')

    # -----------------------------------------------
    # Name the component after the configuration file
    # -----------------------------------------------
    cmp_template = Product.CmpTemplate ('cmp', '{cfg.name}')


    components   = Product.Components (contributors = contributors,
                                       cmp_template = cmp_template,
                                       cfg_template = cfg_template)

    package_ip   = Product.Package.Ip (name    = '{cfg.name}',
                                       vendor  = 'SLAC',
                                       version = '1.0.0',
                                       library = 'hls')

    package_output = Product.Package.Output (format    = 'ip_catalog',
                                             syn       = 'false')

    vivado         = Product.Vivado  (flow ='syn',     syn_dcp = '1')


    return Product (project    = project,
                    components = components,
                    package    = Product.Package (ip     = package_ip,
                                                  output = package_output),
                    vivado     = vivado)
# ------------------------------------------------------------------------------
