---
type: "Dataset"
title: "Población sin especificar su afiliación algún seguro de salud (comunidades)"
description: "“El mapa representa la distribución territorial de la población que no declaró su afiliación a un seguro de salud. Su análisis permite identificar las diferencias espaciales en la disponibilidad y calidad de la información sobre cobertura de aseguramiento.” El Instituto Nacional de Estadísticas, Al…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/metadata.json"
    title: "Metadatos de infospie:layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población sin especificar su afiliación algún seguro de salud (comunidades)"
    alt_label:
      - "infospie:layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1242224
      sha256: "2c4559b44f775678ab91fc12ae408a5a349d8e2bf6de75900f9fe6996b0e488b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8408890
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 721550
      sha256: "6444d7be2f89845a9a09977ca39f2a7e47487ba5159961d78b4a161a732ceedb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604034, -22.85244, -57.682497, -9.790826]
---

# Población sin especificar su afiliación algún seguro de salud (comunidades)

“El mapa representa la distribución territorial de la población que no declaró su afiliación a un seguro de salud. Su análisis permite identificar las diferencias espaciales en la disponibilidad y calidad de la información sobre cobertura de aseguramiento.” El Instituto Nacional de Estadísticas, Al respecto, la información geográfica derivada del Censo de Población y Vivienda 2024 (CPV 2024) se sustenta bajo los siguientes lineamientos técnicos y legales: La base cartográfica de límites de unidades territoriales utilizados para la difusión de los resultados del CPV 2024 se basa en la cobertura oficial del Sistema de Información de Organización Territorial (SIOT), la cual fue remitida formalmente al Instituto Nacional de Estadística (INE) por el Viceministerio de Autonomías el 17 de mayo de 2024. Informar también que la información del CPV 2024 fue actualizada mediante la inclusión de la nueva unidad territorial creada por la "Ley N° 1689 de Creación de la TIOC Challa", conforme a lo dispuesto en la Resolución Administrativa INE/DGE/N° 19/2026 de fecha 20 de febrero de 2026. La información del INE es de uso estrictamente geográfico estadístico y tiene carácter referencial e informativo, destinado a la representación espacial de estadísticas e indicadores censales. Se reitera que el INE no tiene competencia legal en materia de delimitación de unidades territoriales. El uso de esta información es estrictamente para fines estadísticos y no genera precedente ni validez legal para la delimitación de unidades territoriales ni otro tipo de trámites.

## Ficha técnica

- **Capa original:** `infospie:layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24125
- **Extensión WGS84:** `[-69.604034, -22.85244, -57.682497, -9.790826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblacion_sin_especificar_su_afili_a0745d125fcf`).
[^metadata]: Metadatos de infospie:layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblacion_sin_especificar_su_afiliacion_algun_seg_mr53l/datapackage.json`).
