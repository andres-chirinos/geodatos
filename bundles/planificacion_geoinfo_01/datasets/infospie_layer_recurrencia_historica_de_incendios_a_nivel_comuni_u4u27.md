---
type: "Dataset"
title: "Recurrencia histórica de incendios a nivel comunidades 2002-2023"
description: "La presente información muestra la recurrencia de incendios suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y A…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia histórica de incendios a nivel comunidades 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 248532
      sha256: "e65fcd0b5eb9578f108662111bf059f0e85be14f486c314ed9ae98a16670b667"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 621692
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106405
      sha256: "cc173e6076cc031c1dfe0af7c27be9bbfafb6a2da2fa408c5fbdc365cd48d04f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575715, -22.868549, -57.649686, -10.035109]
---

# Recurrencia histórica de incendios a nivel comunidades 2002-2023

La presente información muestra la recurrencia de incendios suscitados en todo el Estado a nivel comunidades, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil mediante los formularios de Evaluación de Daños y Análisis de Necesidades (EDAN) que generan las Unidades de Gestión de Riesgo (UGR) municipales.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 385
- **Extensión WGS84:** `[-69.575715, -22.868549, -57.649686, -10.035109]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_historica_de_incendios_abcb483b34ca`).
[^metadata]: Metadatos de infospie:layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_historica_de_incendios_a_nivel_comuni_u4u27/datapackage.json`).
