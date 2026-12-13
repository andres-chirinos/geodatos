---
type: "Dataset"
title: "layer_cuencas_1kx6k"
description: "Capa vectorial infocapa:layer_cuencas_1kx6k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/metadata.json"
    title: "Metadatos de infocapa:layer_cuencas_1kx6k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cuencas_1kx6k"
    alt_label:
      - "infocapa:layer_cuencas_1kx6k"
      - "geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65617508
      sha256: "6c36e5a2f33cc18004020202724834adae7021e4a38b7e1b589b68f07cd15666"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230256759
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11794022
      sha256: "65e828d866798801599276899ea26ed0ad69fb554f1e603c7c5fdd26d3c1e160"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_cuencas_1kx6k

Capa vectorial infocapa:layer_cuencas_1kx6k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cuencas_1kx6k`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4171
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuencas_1kx6k`).
[^metadata]: Metadatos de infocapa:layer_cuencas_1kx6k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuencas_1kx6k/datapackage.json`).
