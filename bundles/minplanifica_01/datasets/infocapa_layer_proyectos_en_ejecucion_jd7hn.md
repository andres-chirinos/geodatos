---
type: "Dataset"
title: "layer_proyectos_en_ejecucion_jd7hn"
description: "Capa vectorial infocapa:layer_proyectos_en_ejecucion_jd7hn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/metadata.json"
    title: "Metadatos de infocapa:layer_proyectos_en_ejecucion_jd7hn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_proyectos_en_ejecucion_jd7hn"
    alt_label:
      - "infocapa:layer_proyectos_en_ejecucion_jd7hn"
      - "geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5245
      sha256: "befdc07d4d23d4d20521fdf0780230e27484a0f0512a70ca7d9743d3552d95f8"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4226
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21488
      sha256: "6a18b46ae65273cbbc51f3e92c769adca39912a915739ea71462d66c4fd1584d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.758728, -22.4301, -63.130089, -16.74246]
---

# layer_proyectos_en_ejecucion_jd7hn

Capa vectorial infocapa:layer_proyectos_en_ejecucion_jd7hn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_proyectos_en_ejecucion_jd7hn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-67.758728, -22.4301, -63.130089, -16.74246]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyectos_en_ejecucion_jd7hn`).
[^metadata]: Metadatos de infocapa:layer_proyectos_en_ejecucion_jd7hn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyectos_en_ejecucion_jd7hn/datapackage.json`).
