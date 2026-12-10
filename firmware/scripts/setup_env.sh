# ------------------------------------------------------------------------
#
# Description:
#  Sets up the hlsBs-examples and changes the directory to hlsBs-examples
#
# Usage:
#   source <hlsBs-examples-dir>/scripts/setup_env.sh
#
# Parameters:
#   None
#
# Details:
#  A shell function called exSelect is defined which is used to select
#  the example project.  Currently there are 6 example projects,
#      ex0,ex1,ex2,ex3,ex4,ex5
#
# Usage:
# $ exSelect ex1  # Selects example project 'ex1'
# ------------------------------------------------------------------------


# ------------------------------------------------------------------------
#
# This function is merely a way to keep bash variables local. By default
# bash variables in a sourced script are made available in the calling
# scripts shell.  This can have deadly consequences if some other script
# is invoked which uses the same variable name.
#
# In this case, the ruckus setup script is invoked, which may or may not
# use the same variable names. By placing this in a function, the
# variables are kept local.
# ------------------------------------------------------------------------
function setup ()
{
    # --------------------------------
    # Get the full path of this script
    # --------------------------------
    local called=${BASH_SOURCE[0]}

    # ------------------------------
    # Make sure the file was sourced
    # ------------------------------
    if [ $called != $0 ]; then
        # ---------------------------------------
        # Correctly called by sourcing the script
        # Get the absolute path to the script
        # ---------------------------------------
        if [ `uname` == Linux ]; then script_fn=`readlink -fn $called`
        else
            echo "This script only works on Linux"
            return -1
        fi
    else
        # ---------------------------------------------------
        # Incorrectly called by directly executing the script
        # ---------------------------------------------------
        echo "Error: This file must be sourced"
        return -1
    fi

    local script_dir=`dirname $script_fn`
    local prj_root=`dirname $script_dir`

    # ------------------------------------------------------------------
    # Site default: root of the Xilinx/Vitis installations.
    #
    # hlsVersion/hlsVer expand the literal ${version} token (deferred by
    # the single quotes) and search <this>/Vitis for settings64.sh, e.g.
    #   hlsVersion 2025.2 -> /sdf/group/faders/tools/xilinx/2025.2/Vitis
    #
    # The upstream hlsBs documentation recommends keeping site-specific
    # absolute paths OUT of the repo (via a personal 'hlsToolChain' alias).
    #
    # For an examples/tutorial repo, convenience wins: default it here so
    # the tutorial runs out-of-the-box at SLAC, but ONLY when the user has
    # not already defined it (an external definition of HLSBS_XILINX_SETUP
    # alias still wins).
    # ------------------------------------------------------------------
    if [[ -z "${HLSBS_XILINX_SETUP}" ]]; then
        local slac_xilinx='/sdf/group/faders/tools/xilinx'
        if [[ -d "${slac_xilinx}" ]]; then
            export HLSBS_XILINX_SETUP=${slac_xilinx}'/${version}'
        else
            echo -e  "\nERROR: The directory to the Xilinx tools was not found"
            echo -e    " path: ${slac_xilinx}\n"
            echo -e    "     * This is a SLAC path"
            echo -e    "     * See the hlsBs documentation to see how to define this for your site\n"
            return -1
       fi
    fi

    # ------------------------------
    # Source the ruckus setup script
    # ------------------------------
    source ${prj_root}/submodules/ruckus/vitis/hlsBs/scripts/setup_hls.sh

    # -----------------------------------------------------------
    # Make the names of the 3 example's Project scripts available
    # Design choice:
    #   1. Define as environment variables
    #      Advantage: Can more easily set the project on the
    #                 command line, i.e. --project=ex1
    #   2. Could also be defined in the exSelect function
    #      Advantage: Does not pollute the  environment variables
    # -----------------------------------------------------------
    export ex0=${prj_root}/ex0/project/Streams.py
    export ex1=${prj_root}/ex1/project/Streams.py
    export ex2=${prj_root}/ex2/project/Streams.py
    export ex3=${prj_root}/ex3/project/Streams.py
    export ex4=${prj_root}/ex4/project/Streams.py
    export ex5=${prj_root}/ex5/project/Streams.py
    export ex6=${prj_root}/ex6/project/Streams.py
    export ex7=${prj_root}/ex7/project/Streams.py

    # ---------------------------------------
    # Change to hlsBs-examples root directory
    # ---------------------------------------
    cd ${prj_root}
}
# ------------------------------------------------------------------------


# ----------------------------------------------------
# Execute the setup
# Then unset the setup function name,
# This keeps 'setup' from polluting the caller's shell
# ----------------------------------------------------
setup;
unset -f setup
# ----------------------------------------------------


# ------------------------------------------------------------------------
#
# Description:
#  Shell function to select the example project
#
# Parameters
#  The example to select, i.e. one of ex0, ex1, ex2, ex3, ex4, ex5, ex6
#
# Usage:
#  $ exSelect [ ex0 | ex1 | ex2 | ex3 | ex4 | ex5 | ex6 ]
#
# Example:
#  $ exSelect ex1
#  Select ex1 as the project
# ------------------------------------------------------------------------
function exSelect ()
{
    local  x=$1
    local ex=${!x}
    echo "ex = $ex"
    if [[  -f "${ex}" ]]; then
        export HLSBS_PROJECT=${ex}
    else
        echo "ERROR: No project $ex found"
        return -1
    fi
}
# ------------------------------------------------------------------------
