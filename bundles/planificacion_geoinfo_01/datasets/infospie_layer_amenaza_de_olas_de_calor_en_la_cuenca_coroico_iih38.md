---
type: "Dataset"
title: "Amenaza de olas de calor en la Cuenca Coroico"
description: "El mapa muestra la amenaza de olas de calor en la Cuenca Coroico. Este mapa representa la distribución de la amenaza de olas de calor en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las áreas están clasificadas en cinco categorías de amenaza: muy baja, baja, media, alta…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de olas de calor en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386406
      sha256: "574c8f16a42d1fbd1373e6b761f209bb22752fc46254428d07c8094fb3620424"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1320784
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 184658
      sha256: "35fcf6db83a846da60642a6027579791debfd798408847b2d1524a18c9d026c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538687, -16.411893, -67.22697, -15.10087]
---

# Amenaza de olas de calor en la Cuenca Coroico

El mapa muestra  la amenaza de olas de calor en la Cuenca Coroico. Este mapa representa la distribución de la amenaza de olas de calor en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las áreas están clasificadas en cinco categorías de amenaza: muy baja, baja, media, alta y muy alta, las cuales se diferencian en diferentes tonalidades representadas en el mapa. El municipio de Teoponte se identifica como el más crítico, con un 72% de su territorio en amenaza muy alta, seguido por Tipuani 51%, Guanay 27% y Coripata 19%, lo que los posiciona como zonas altamente vulnerables.
En la categoría de amenaza alta, destacan Caranavi con un 65%, Tipuani 48%, Coroico 38% y Coripata 39%, reflejando una exposición significativa al calor extremo. Por su parte, los municipios de Coripata 47% y Coroico 42% concentran la mayor proporción de áreas en amenaza media, indicando condiciones intermedias pero relevantes.
En las categorías de amenaza baja y muy baja, los municipios de La Paz con el 33% y Guanay con el 18%, registran las áreas con menor vulnerabilidad, evidenciando condiciones más favorables.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 274
- **Extensión WGS84:** `[-68.538687, -16.411893, -67.22697, -15.10087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_c8b2abbeb7c7`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_iih38/datapackage.json`).
