---
type: "Dataset"
title: "layer_densidad_aparente_fmhybj"
description: "Capa vectorial infocapa:layer_densidad_aparente_fmhybj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/metadata.json"
    title: "Metadatos de infocapa:layer_densidad_aparente_fmhybj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_densidad_aparente_fmhybj"
    alt_label:
      - "infocapa:layer_densidad_aparente_fmhybj"
      - "geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11180466
      sha256: "22a47de4df6a66ef788785fe55748072a84790dcbb7ccdcf88ed564ef6d57c26"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40676623
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6300367
      sha256: "55b2ad3f449cb4dcd17cf26124872fb954bffa1d307d17ecdd2c8f6708816c9b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645084, -22.904238, -57.454434, -9.673519]
---

# layer_densidad_aparente_fmhybj

Capa vectorial infocapa:layer_densidad_aparente_fmhybj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_densidad_aparente_fmhybj`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1222
- **Extensión WGS84:** `[-69.645084, -22.904238, -57.454434, -9.673519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_fmhybj`).
[^metadata]: Metadatos de infocapa:layer_densidad_aparente_fmhybj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_fmhybj/datapackage.json`).
