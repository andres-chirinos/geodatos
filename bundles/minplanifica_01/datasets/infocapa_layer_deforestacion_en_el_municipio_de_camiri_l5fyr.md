---
type: "Dataset"
title: "layer_deforestacion_en_el_municipio_de_camiri_l5fyr"
description: "Capa vectorial infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_en_el_municipio_de_camiri_l5fyr"
    alt_label:
      - "infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33767
      sha256: "55b132c4711c73e617a6f8fc3c5b49c1bfb01e1964301db132e883750acb25f2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84572
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53748
      sha256: "54c9fc66a3ba8b92e6421a7fb1692c406303f5a7f688e8d6f59037bd6bd031a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.049035, 37.211197, -67.834956, 37.419294]
---

# layer_deforestacion_en_el_municipio_de_camiri_l5fyr

Capa vectorial infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.049035, 37.211197, -67.834956, 37.419294]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_en_el_municipio_de_camiri_l5fyr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_en_el_municipio_de_camiri_l5fyr/datapackage.json`).
