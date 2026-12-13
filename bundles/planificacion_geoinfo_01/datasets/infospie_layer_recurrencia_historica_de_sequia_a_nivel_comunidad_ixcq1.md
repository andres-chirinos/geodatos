---
type: "Dataset"
title: "Recurrencia histórica de sequía a nivel comunidades 2002-2023"
description: "La presente información muestra la recurrencia de sequias suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Aná…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia histórica de sequía a nivel comunidades 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 359330
      sha256: "7d85eba0d521e15bbdd9858a3544bd65af74fde3535463aadc2f5f1add7cd59a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 953579
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 156264
      sha256: "4a9a829beab5aa0b69200cc63f65ec3bbf9e4d9f2f2f0e7aefd1f2e7a7a871f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.558004, -22.883215, -57.762383, -10.32997]
---

# Recurrencia histórica de sequía a nivel comunidades 2002-2023

La presente información muestra la recurrencia de sequias suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Análisis de Necesidades (EDAN) que generan las Unidades de Gestión de Riesgo (UGR) municipales.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 366
- **Extensión WGS84:** `[-69.558004, -22.883215, -57.762383, -10.32997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_sequia_a_740c8ef3c0d9`).
[^metadata]: Metadatos de infospie:layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_sequia_a_nivel_comunidad_ixcq1/datapackage.json`).
