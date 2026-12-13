---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Lagunas"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante de las lagunas en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/metadata.json"
    title: "Metadatos de geonode:lagos_lagunas_poopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Lagunas"
    alt_label:
      - "geonode:lagos_lagunas_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10016
      sha256: "64e21cf72ddf649116772da49260eecfa088bb496dbed74f130078aed31cc7a9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17581
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26222
      sha256: "3b318e04701bc2e0b00f4494690be46fe2efdbc3464d69cd5641bc8b33b9c68d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.741707, -19.158325, -66.706929, -17.681413]
---

# Plan Director Cuenca Lago Poopó - Lagunas

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante de las lagunas en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:lagos_lagunas_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-67.741707, -19.158325, -66.706929, -17.681413]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagos_lagunas_poopo`).
[^metadata]: Metadatos de geonode:lagos_lagunas_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagos_lagunas_poopo/datapackage.json`).
