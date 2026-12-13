---
type: "Dataset"
title: "Proyectos manejo integral de cuencas."
description: "El mapa presenta proyectos de Manejo Integral de Cuencas (MIC) de la Dirección General de Recursos Hídricos, del Viceministerio de Recursos Hídricos y Riego (VRHR) con corte al 30/06/2021 en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/metadata.json"
    title: "Metadatos de infospie:layer_proyectos_manejo_integral_de_cuencas_vs3g7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos manejo integral de cuencas."
    alt_label:
      - "infospie:layer_proyectos_manejo_integral_de_cuencas_vs3g7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2450049
      sha256: "0f364beb1913c73c6605821b52291c9af77ef12168cfc49762f2bb23dc39b71f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5774531
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 212762
      sha256: "05dca99f858a920193c3c495fd111943ad0473428a1c51f9c829ab0670fa514c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.287287, -22.077366, -63.418764, -10.76544]
---

# Proyectos manejo integral de cuencas.

El mapa presenta proyectos de Manejo Integral de Cuencas (MIC) de la Dirección General de Recursos Hídricos, del Viceministerio de Recursos Hídricos y Riego (VRHR) con corte al 30/06/2021 en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_proyectos_manejo_integral_de_cuencas_vs3g7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 223
- **Extensión WGS84:** `[-69.287287, -22.077366, -63.418764, -10.76544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7`).
[^metadata]: Metadatos de infospie:layer_proyectos_manejo_integral_de_cuencas_vs3g7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_manejo_integral_de_cuencas_vs3g7/datapackage.json`).
