/*
** svn $Id: upwelling.h 1054 2021-03-06 19:47:12Z arango $
*******************************************************************************
** Copyright (c) 2002-2021 The ROMS/TOMS Group                               **
**   Licensed under a MIT/X style license                                    **
**   See License_ROMS.txt                                                    **
*******************************************************************************
**
** Options for Upwelling Test.
**
** Application flag:   UPWELLING
** Input script:       roms_upwelling.in
*/

/* ADMIN */
#define PROFILE            /* time profiling */
#define DEFLATE            /* set compression NetCDF-4/HDF5 format files */
#define HDF5               /* create NetCDF-4/HDF5 format files */
#define NO_LBC_ATT         /* not check NLM_LBC global attribute on restart */
#define CURVGRID           /* define if using  curvilinear coordinate grid*/
#undef  AVERAGES           /* output average files */

/* BASICS */
#define MASKING             /* define if there is land in the domain */
#define SOLVE3D            /* define if solving 3D primitive equations */
#define UV_ADV             /* turn ON advection terms */
#define UV_COR             /* turn ON Coriolis term */
#define DJ_GRADPS          /* Splines density  Jacobian (Shchepetkin, 2000) */
#define NONLIN_EOS         /* define if using nonlinear equation of state */
#define SALINITY           /* define if using salinity */
#define UV_QDRAG           /* turn ON quadratic bottom friction */
#define LIMIT_BSTRESS      /* Limit bottom stress to maintain bottom velocity direction */

/* MIXING */
#define UV_VIS2            /* turn ON Laplacian horizontal mixing */
#define TS_DIF2            /* turn ON Laplacian horizontal mixing */
#undef TS_MIX_STABILITY   /* weighting diffusion between two time levels */ 

#define MIX_GEO_TS         /* mixing on geopotential (constant Z) surfaces */
#define MIX_S_UV           /* mixing on model surfaces */

#undef RI_SPLINES         /* conservative, parabolic splines reconstruction */
#undef SPLINES_VVISC      /* splines reconstruction of vertical viscosity */
#undef SPLINES_VDIFF      /* splines reconstruction of vertical diffusion */

#define LIMIT_VDIFF         /* do not impose an upper limit on vertical diffusion */
#define LIMIT_VVISC         /* do not impose an upper limit on vertical viscosity */

#ifdef GLS_MIXING
# define N2S2_HORAVG       /* Activate horizontal smoothing of buoyancy/shear */
# define CRAIG_BANNER      /* Craig and Banner wave breaking surface flux */
# define CANUTO_A          /* Canuto A-stability function formulation */
# define CHARNOK           /* Charnok surface roughness from wind stress */
# undef  K_C4ADVECTION
#endif

/* ATMOSPHERIC FORCING */
#define ANA_BSFLUX         /* analytical bottom salinity flux */
#define ANA_BTFLUX         /* analytical bottom temperature flux */
#define ANA_SRFLUX        /* analytical surface shortwave radiation flux */
#define WIND_MINUS_CURRENT  /* use if compute effective wind by removing current */

#if defined DUMMY_WEATHER || defined PGETESTS
# define ANA_SMFLUX        /* analytical surface momentum stress */
# define ANA_SSFLUX        /* analytical surface salinity flux */
# define ANA_STFLUX        /* analytical surface net heat flux */
#endif      

#ifdef BULK_FLUXES
# define LIMIT_STFLX_COOLING /* Suppress further cooling if SST is at freezing point */
# define ATM_PRESS          /* use to impose atmospheric pressure onto sea surface */
# define SOLAR_SOURCE       /* define solar radiation source term */
# define EMINUSP           /* turn ON internal calculation of E-P */
# define ALBEDO            /* use albedo equation for shortwave radiation */
# define LONGWAVE          /* Compute net longwave radiation internally */
# define COOL_SKIN         /* turn ON cool skin correction */
# define PRESS_COMPENSATE
#endif

/* TIDES */
#ifndef NOTIDES 
# define SSH_TIDES          /* turn on computation of tidal elevation, default define */
# define UV_TIDES           /* turn on computation of tidal currents */
# define ADD_FSOBC          /* Add tidal elevation to processed OBC data, default define */
# define ADD_M2OBC          /* Add tidal currents  to processed OBC data */
#endif

/* LATERAL BOUNDARIES */
#define RADIATION_2D       /* use if tangential phase speed in radiation conditions */
#undef IMPLICIT_NUDGING   /* use if implicit nudging term in momentum radiation */

/* For PGE tests with no forcing */
#ifdef PGETESTS
# define ANA_INITIAL
#endif

/* Use radiation forcing explicitly from atm model forcing*/
#ifdef EXPLICIT_ATMRADIATION
# undef ANA_SRFLUX
# undef LONGWAVE
# define LONGWAVE_OUT
#endif
