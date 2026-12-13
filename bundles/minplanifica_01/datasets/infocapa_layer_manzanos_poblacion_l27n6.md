---
type: "Dataset"
title: "layer_manzanos_poblacion_l27n6"
description: "Capa vectorial infocapa:layer_manzanos_poblacion_l27n6 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/metadata.json"
    title: "Metadatos de infocapa:layer_manzanos_poblacion_l27n6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_manzanos_poblacion_l27n6"
    alt_label:
      - "infocapa:layer_manzanos_poblacion_l27n6"
      - "geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63375423
      sha256: "4ac3bc0fd2651f4ab92007623e8e30af840eaab0b268309c18d7b21d6439a4e9"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224732759
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14639759
      sha256: "9bb198741296364d797bd9b0d52a7a3b82f2dfc866c0a1e4543031beb0e8c9db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.488982, -22.853756, -57.700112, -10.05575]
---

# layer_manzanos_poblacion_l27n6

Capa vectorial infocapa:layer_manzanos_poblacion_l27n6 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_manzanos_poblacion_l27n6`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 187357
- **Extensión WGS84:** `[-69.488982, -22.853756, -57.700112, -10.05575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_l27n6`).
[^metadata]: Metadatos de infocapa:layer_manzanos_poblacion_l27n6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_l27n6/datapackage.json`).
