---
type: "Dataset"
title: "layer_emprendimiento_24ene"
description: "Capa vectorial infocapa:layer_emprendimiento_24ene de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/metadata.json"
    title: "Metadatos de infocapa:layer_emprendimiento_24ene en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_emprendimiento_24ene"
    alt_label:
      - "infocapa:layer_emprendimiento_24ene"
      - "geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5463
      sha256: "7a1f94ff3da1206f0be27db6b821d8e82ef9a34d13f7a5a8eb9ce66fe6792e01"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10065
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19690
      sha256: "d926d5b7f925f26a92f0122069254b8c9f77e1eeb789e11705cf7b22903230e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039043, -21.77741, -64.915058, -14.42306]
---

# layer_emprendimiento_24ene

Capa vectorial infocapa:layer_emprendimiento_24ene de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_emprendimiento_24ene`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039043, -21.77741, -64.915058, -14.42306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_emprendimiento_24ene`).
[^metadata]: Metadatos de infocapa:layer_emprendimiento_24ene en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_emprendimiento_24ene/datapackage.json`).
