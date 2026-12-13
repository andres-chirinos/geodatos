---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Isoyetas"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra las isolíneas que presentan la misma precipitación en la unidad de tiempo considerada en la cuenca, en el marco del Plan Director de la Cuenca del Río Yapacaní."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/metadata.json"
    title: "Metadatos de geonode:isoyetas_yapacani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Isoyetas"
    alt_label:
      - "geonode:isoyetas_yapacani"
      - "geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42406
      sha256: "177670c000ff62f01696cda1203c5e3ce47454b008d42314161d471a73af7808"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98708
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32149
      sha256: "7559ee2eed6bb77729de7f3cc6a7019d97a547afb35a9c47d83d6e8a4996aad8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.316526, -18.494921, -63.497708, -16.979583]
---

# Plan Director Cuenca Río Yapacaní – Isoyetas

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra las isolíneas que presentan la misma precipitación en la unidad de tiempo considerada en la cuenca, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_yapacani`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-64.316526, -18.494921, -63.497708, -16.979583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_yapacani`).
[^metadata]: Metadatos de geonode:isoyetas_yapacani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_yapacani/datapackage.json`).
