#-----------------------------------------------------------------------------
# Title      : hlsBs project descriptor -- ex2 (builds of pipelined app)
#-----------------------------------------------------------------------------
# Description:
# ex2: two builds, one targeting two FPGAs, the other one FPGA, 3 components.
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
# Accepting the default directory layout so no get_project_root,_workspace,etc
# ------------------------------------------------------------------------------

# ------------------------------------------------------------------------------
def get_products (project) :

    Product   = project.Product
    code_root = os.path.join (project.root, '../shared')

    includes  = Product.IncludePaths (root      =  code_root,
                                      paths     ='include')

    tb_srcs   = Product.Sources      (root      =  code_root,
                                      files     = 'src/streams/StreamsTb.cc',
                                      includes  = includes,
                                      defines   = None)

    syn_srcs  = Product.Sources      (root      =  code_root,
                                      files     = 'src/streams/StreamsHls.cc',
                                      includes  = includes,
                                      defines   = None)

    buildA    = Product.Build        (id         = 'streamA',
                                      top        =   'doit',
                                      tb         =  tb_srcs,
                                      syn        = syn_srcs,
                                      csim_argv  = "",
                                      cosim_argv = "")

    buildB    = Product.Build        (id         = 'streamB',
                                      top        =   'doit',
                                      tb         =  tb_srcs,
                                      syn        = syn_srcs,
                                      csim_argv  = "",
                                      cosim_argv = "")

    fpgas    = [ Product.Fpga ('6ns', 'xcku115-flvb2104-2-i', '6',  None),
                 Product.Fpga ('5ns', 'xcku115-flvb2104-1-i', '5',  None)]

    # ----------------------------------------------------------------
    # Create 3 components, 2 different builds
    #    streamA-6ns
    #    streamA-5ns
    #    streamB-5ns
    #
    # Note: the 'build' and 'fpga' strings are the prefix of the
    #       constructed product parameters.
    #
    #       See cfg_template which includes {build.id} and {fpga.id}
    #       The 'build' and 'fpga' prefixes are those strings.
    # ----------------------------------------------------------------
    ctb_builds   = ( Product.CtbBuilds ('build', buildA),
                     Product.CtbBuilds ('build', buildB))

    ctb_fpgas    = ( Product.CtbFpgas  ( 'fpga',           fpgas),
                     Product.CtbFpgas  ( 'fpga',           fpgas[1]))

    contributors = (Product.Contributors (ctb_builds[0], ctb_fpgas[0]),
                    Product.Contributors (ctb_builds[1], ctb_fpgas[1]))

    cmp_template = Product.CmpTemplate ('cmp', '{build.id}-{fpga.id}')
    cfg_template = Product.CfgTemplate ('cfg', '{cmp.name}')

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


# ------------------------------------------------------------------------------
def get_ip (project, info) :

    # ---------------------------------------------------------
    # Use the fpga part to decide the compatiable FPGA families
    # NOTE: This is totally unrealistic, it is just meant to
    #       illustrate how to use the information to choose
    #
    # The info includes
    #   info.cmp_name: component name
    #   info.fpga    : part, clock, uncertainty
    # ---------------------------------------------------------
    if  info.fpga.part == 'xcku115-flvb2104-2-i':
        family = ('kintex7,kintexu,kintexuplus')
    else:
        family = ('artix7,kintex7,virtex7,zynq,kintexu,virtexu,kintexuplus,'
                  'virtexuplus,virtexuplusHBM,zynqplus,zynquplusRFSOC,versal')

    # ------------------------------------------------
    # Only specify the family, default everything else
    # ------------------------------------------------
    ip = project.Ip (family = family)

    return ip
# ------------------------------------------------------------------------------
