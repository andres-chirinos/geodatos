---
type: "Dataset"
title: "layer_proyecto_en_estudio_k0r67"
description: "Capa vectorial infocapa:layer_proyecto_en_estudio_k0r67 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/metadata.json"
    title: "Metadatos de infocapa:layer_proyecto_en_estudio_k0r67 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_proyecto_en_estudio_k0r67"
    alt_label:
      - "infocapa:layer_proyecto_en_estudio_k0r67"
      - "geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3865
      sha256: "546e071bef9330714cf09af0deeabbe82b186cf0aa826d2b9ba16781d48e82d7"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2667
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21574
      sha256: "8b23e82a44721b2535171866c9a22683edb9132f49504268b013346a37906862"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.360446, -18.381715, -63.154441, -16.641625]
---

# layer_proyecto_en_estudio_k0r67

Capa vectorial infocapa:layer_proyecto_en_estudio_k0r67 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_proyecto_en_estudio_k0r67`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.360446, -18.381715, -63.154441, -16.641625]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_proyecto_en_estudio_k0r67`).
[^metadata]: Metadatos de infocapa:layer_proyecto_en_estudio_k0r67 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_proyecto_en_estudio_k0r67/datapackage.json`).
