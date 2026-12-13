---
type: "Dataset"
title: "Unidades Hidrograficas de Gestión (UHG)"
description: "El mapa presenta las Unidades Hidrográficas de Gestión (UHG). En el Plan Plurinacional de Recursos Hídricos 2021-2025 (PPRH 2021-2025) se han discriminado diferentes tipos de Unidades Hidrográficas (UHs). En el PPRH 2021-2025 se definen a las unidades hidrográficas como áreas de drenaje limitadas p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/metadata.json"
    title: "Metadatos de infospie:layer_unidades_hidrograficas_de_gestion_uhg_1ix95 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas de Gestión (UHG)"
    alt_label:
      - "infospie:layer_unidades_hidrograficas_de_gestion_uhg_1ix95"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29779951
      sha256: "df467ff35b312d1aa61eae5d1b517032d7b922c8e52aea4b22d765182eb5ab87"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97057025
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5477404
      sha256: "be07c9d49370aa22f4bcfc379733c82e7a2ec9c4055cd9b03e4015e95f49888b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas de Gestión (UHG)

El mapa presenta las Unidades Hidrográficas de Gestión (UHG). En el Plan Plurinacional de Recursos Hídricos 2021-2025 (PPRH 2021-2025) se han discriminado diferentes tipos de Unidades Hidrográficas (UHs). En el PPRH 2021-2025 se definen a las unidades hidrográficas como áreas de drenaje limitadas por líneas divisorias de aguas o (parteaguas). Las Unidades Hidrográficas de Gestión (UHG) tienen clasificación estratégica para una gestión y gobernanza por Plataformas Interinstitucionales y con apoyo de las Unidades Gestoras de Cuenca. Son 170 Unidades Hidrográficas a Nivel Pfafstetter 3 y 4.

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_hidrograficas_de_gestion_uhg_1ix95`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95`).
[^metadata]: Metadatos de infospie:layer_unidades_hidrograficas_de_gestion_uhg_1ix95 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_hidrograficas_de_gestion_uhg_1ix95/datapackage.json`).
