---
type: "Dataset"
title: "layer_inseguridad_alimentaria_por_categoria_vxszn"
description: "Capa vectorial infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/metadata.json"
    title: "Metadatos de infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_inseguridad_alimentaria_por_categoria_vxszn"
    alt_label:
      - "infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn"
      - "geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2106654
      sha256: "af42a1436f9972d9da5a4245eda08dd71a5794ba422b21d92660d95ddab5490c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11074741
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 407362
      sha256: "55f1cdc798884e2dc13641ed5581d85eb6162fe3697275e59d472f813694da4d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# layer_inseguridad_alimentaria_por_categoria_vxszn

Capa vectorial infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22393
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn`).
[^metadata]: Metadatos de infocapa:layer_inseguridad_alimentaria_por_categoria_vxszn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_inseguridad_alimentaria_por_categoria_vxszn/datapackage.json`).
