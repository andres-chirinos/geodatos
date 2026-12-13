---
type: "Dataset"
title: "layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn"
description: "Capa vectorial infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn"
    alt_label:
      - "infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 200977
      sha256: "f89cd5c951dfa7141a381a88cfc3ce2b164315e087738c7618523258cac8f172"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 651573
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114874
      sha256: "e10b712f03a098a0236bc3576edeee3c019cdfa7c429b77520ad818f59c55033"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538687, -16.411893, -67.22697, -15.10087]
---

# layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn

Capa vectorial infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-68.538687, -16.411893, -67.22697, -15.10087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_olas_de_calor_en_la_cue_02846c227865`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_nlmwn/datapackage.json`).
