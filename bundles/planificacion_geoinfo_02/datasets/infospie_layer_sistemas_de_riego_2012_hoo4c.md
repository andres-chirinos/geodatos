---
type: "Dataset"
title: "layer_sistemas_de_riego_2012_hoo4c"
description: "Capa vectorial infospie:layer_sistemas_de_riego_2012_hoo4c de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/metadata.json"
    title: "Metadatos de infospie:layer_sistemas_de_riego_2012_hoo4c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sistemas_de_riego_2012_hoo4c"
    alt_label:
      - "infospie:layer_sistemas_de_riego_2012_hoo4c"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 218475
      sha256: "482118d8f976e6ae4c1e12e956ed9a03286119b08bc35d190ed8490bbd85ea47"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1831011
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 156021
      sha256: "bf188d7ffc39f5cedc338458983d8e612a5122ae953b5a0bf2572e78127d0830"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.45, -22.720278, -59.751411, -13.757064]
---

# layer_sistemas_de_riego_2012_hoo4c

Capa vectorial infospie:layer_sistemas_de_riego_2012_hoo4c de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_sistemas_de_riego_2012_hoo4c`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5817
- **Extensión WGS84:** `[-69.45, -22.720278, -59.751411, -13.757064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_hoo4c`).
[^metadata]: Metadatos de infospie:layer_sistemas_de_riego_2012_hoo4c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_hoo4c/datapackage.json`).
