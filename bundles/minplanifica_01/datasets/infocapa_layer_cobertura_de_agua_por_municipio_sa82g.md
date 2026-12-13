---
type: "Dataset"
title: "layer_cobertura_de_agua_por_municipio_sa82g"
description: "Capa vectorial infocapa:layer_cobertura_de_agua_por_municipio_sa82g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/metadata.json"
    title: "Metadatos de infocapa:layer_cobertura_de_agua_por_municipio_sa82g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cobertura_de_agua_por_municipio_sa82g"
    alt_label:
      - "infocapa:layer_cobertura_de_agua_por_municipio_sa82g"
      - "geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7551482
      sha256: "9722e5709a788799e55212d8583c24e3d056b65b5a539cd2c8a30ec263e1d9d9"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25206444
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1894828
      sha256: "292d1911beb4b8aac26e2071f79a9debdc471abde36d1a9b09f70f5f89b4e374"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_cobertura_de_agua_por_municipio_sa82g

Capa vectorial infocapa:layer_cobertura_de_agua_por_municipio_sa82g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cobertura_de_agua_por_municipio_sa82g`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cobertura_de_agua_por_municipio_sa82g`).
[^metadata]: Metadatos de infocapa:layer_cobertura_de_agua_por_municipio_sa82g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cobertura_de_agua_por_municipio_sa82g/datapackage.json`).
