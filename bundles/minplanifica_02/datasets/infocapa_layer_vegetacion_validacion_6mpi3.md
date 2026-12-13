---
type: "Dataset"
title: "layer_vegetacion_validacion_6mpi3"
description: "Capa vectorial infocapa:layer_vegetacion_validacion_6mpi3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/metadata.json"
    title: "Metadatos de infocapa:layer_vegetacion_validacion_6mpi3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_vegetacion_validacion_6mpi3"
    alt_label:
      - "infocapa:layer_vegetacion_validacion_6mpi3"
      - "geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8459193
      sha256: "808a86477b75792eef2a5dcadd6849e8db8ad0cff986941c3494145c874aa6ad"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24307442
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4225244
      sha256: "48a7817f92db4cd11c10ed30bee91ffc94baae74e5acd6c1289569c3e3bd1899"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# layer_vegetacion_validacion_6mpi3

Capa vectorial infocapa:layer_vegetacion_validacion_6mpi3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_vegetacion_validacion_6mpi3`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_vegetacion_validacion_6mpi3`).
[^metadata]: Metadatos de infocapa:layer_vegetacion_validacion_6mpi3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_vegetacion_validacion_6mpi3/datapackage.json`).
