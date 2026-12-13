---
type: "Dataset"
title: "layer_hidroecoregiones_nmrjf"
description: "Capa vectorial infocapa:layer_hidroecoregiones_nmrjf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/metadata.json"
    title: "Metadatos de infocapa:layer_hidroecoregiones_nmrjf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_hidroecoregiones_nmrjf"
    alt_label:
      - "infocapa:layer_hidroecoregiones_nmrjf"
      - "geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9615575
      sha256: "8287ccf28ff507be9a87e5d5d8e871bc1cab66fefce5835a9816898a38e4bf4d"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33051216
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2442935
      sha256: "ba5201026499071687a27d141badbeb00f41f1dc33acd6387f32c9e453649c10"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.035251, -22.906851, -57.454848, -9.669756]
---

# layer_hidroecoregiones_nmrjf

Capa vectorial infocapa:layer_hidroecoregiones_nmrjf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_hidroecoregiones_nmrjf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1627
- **Extensión WGS84:** `[-70.035251, -22.906851, -57.454848, -9.669756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_hidroecoregiones_nmrjf`).
[^metadata]: Metadatos de infocapa:layer_hidroecoregiones_nmrjf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_hidroecoregiones_nmrjf/datapackage.json`).
