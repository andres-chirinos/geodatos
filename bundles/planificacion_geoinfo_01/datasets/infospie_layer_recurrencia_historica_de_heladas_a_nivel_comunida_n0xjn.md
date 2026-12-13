---
type: "Dataset"
title: "Recurrencia histórica de heladas a nivel comunidades 2002-2023"
description: "La presente información muestra la recurrencia de heladas suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Aná…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia histórica de heladas a nivel comunidades 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 225484
      sha256: "84509056625dcb1435c6c48d841aa0202473f12c70d45b110cde82cbd0604672"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 616960
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 111474
      sha256: "54dfe4c22be8b524ed94bea992776fa0e45412c581e4cc3dcc40e27228fa033a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572585, -22.874811, -59.703718, -14.771216]
---

# Recurrencia histórica de heladas a nivel comunidades 2002-2023

La presente información muestra la recurrencia de heladas suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Análisis de Necesidades (EDAN) que generan las Unidades de Gestión de Riesgo (UGR) municipales.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 234
- **Extensión WGS84:** `[-69.572585, -22.874811, -59.703718, -14.771216]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_heladas_a_c65b58c8c706`).
[^metadata]: Metadatos de infospie:layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_heladas_a_nivel_comunida_n0xjn/datapackage.json`).
