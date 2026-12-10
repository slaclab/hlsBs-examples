#-----------------------------------------------------------------------------
# Title      : hlsBs project descriptor -- ex4 (#define values)
#-----------------------------------------------------------------------------
# Description:
# ex4: uses two #define values pairs x 2 FPGAs, resulting in
#          (2 values x 2 values x 2 FPGAs = 8 components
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
def get_products (project) :

    Product      = project.Product
    code_root    = os.path.join (project.root, '../shared')

    # -----------------------------------------------------------------
    # These values are included via a #define specified at compile-time
    # -----------------------------------------------------------------
    defines  = (Product.DefineValue  (name = 'DEF_SEED', value =  '{def.value}'),
                Product.DefineValue  (name = 'DFX_SEED', value = '{defx.value}'))

    includes = Product.IncludePaths  (root       = code_root,
                                      paths      = 'include')

    tb_srcs  = Product.Sources       (root       = code_root,
                                      files      = 'src/streams/StreamsTb.cc',
                                      includes   = includes,
                                      defines    = defines)

    syn_srcs = Product.Sources       (root       = code_root,
                                      files      = 'src/streams/StreamsHls.cc',
                                      includes   = includes,
                                      defines    = None)

    build    = Product.Build         (id         = 'streams',
                                      top        = 'doit',
                                      tb         = tb_srcs,
                                      syn        = syn_srcs,
                                      csim_argv  = "",
                                      cosim_argv = "")

    # --------------------------------------------------
    # The following symbolics are exported to be used in
    # configuration and component name generation
    #     fpga.part fpga.clock and fpga.id
    # --------------------------------------------------
    fpgas    = [ Product.Fpga  ('6ns', 'xcku115-flvb2104-2-i', '6',  None),
                 Product.Fpga  ('5ns', 'xcku115-flvb2104-2-i', '5',  None) ]

    values0   = ( Product.Value (id = None,  value = 20),
                  Product.Value (id = 'D30', value = 30) )

    values1   = ( Product.Value (id = 'X21', value = 21),
                  Product.Value (id = 'X31', value = 31) )
    # --------------------------------------------------------------------------
    # These are the contributes defining the set of components
    #   The Builds and Fpgas are mandatory
    #   The Values contributor makes #define macros available.
    #       This has the advantage of providing these without editting the code.
    #
    # The 'build', 'def'/'defx',  and 'fpga' act as prefixes for the attributes.
    #
    # Have already encountered the FPGAs attributes
    #     fpga                - The fully Fpga class
    #     fpga.part           - The Fpga part
    #     fpga.clock          - The fpga clock
    #     fpga.uncertainty    - The fpga clock uncertainty
    #     fpga.id             - User assigned identifier
    #
    # For the Values these attributes are
    #     def.id       defx.id
    #     def.value    defx.value
    # -------------------------------------------------------------------------
    contributors = Product.Contributors (
                           Product.CtbBuilds ('build',   build),
                           Product.CtbFpgas  ('fpga',    fpgas),
                           Product.CtbValues ('def',   values0),
                           Product.CtbValues ('defx',  values1))

    # -----------------------------------------------------------------------
    # Construct the component template to create a unique name.
    #
    # To ensure uniqueness, in general, it must contain a symbolic name
    # from each of the components classes, here Builds, Values, Fpgas.
    # The exception is if the class has only 1 member.
    #
    #  e.g.  <workspace>/stream-20-X21-6ns
    # -----------------------------------------------------------------------
    cmp_template = Product.CmpTemplate ('cmp', '{build.id}-{def.id}-{defx.id}-{fpga.id}')

    # -----------------------------------------------
    # Name the configuration file after the component
    # -----------------------------------------------
    cfg_template = Product.CfgTemplate ('cfg', '{cmp.name}')

    components     = Product.Components (contributors = contributors,
                                         cfg_template = cfg_template,
                                         cmp_template = cmp_template)

    package_ip     = Product.Package.Ip (name    = '{cfg.name}',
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
