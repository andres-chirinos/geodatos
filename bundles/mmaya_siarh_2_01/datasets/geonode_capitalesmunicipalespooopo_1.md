---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Capitales Municipales"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las capitales municipales, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/metadata.json"
    title: "Metadatos de geonode:capitalesmunicipalespooopo_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Capitales Municipales"
    alt_label:
      - "geonode:capitalesmunicipalespooopo_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8004
      sha256: "df289f05a98ec35198b8d7bf2a9a5106e06c7f2058da64197a343cf25da06075"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18560
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28350
      sha256: "07c7c56ef7a9403286e68fc5034b6c1c28568167d371ea5823e111bc539d7ba8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.146077, -20.460392, -66.064283, -17.139833]
---

# Plan Director Cuenca Lago Poopó - Capitales Municipales

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las capitales municipales, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:capitalesmunicipalespooopo_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.146077, -20.460392, -66.064283, -17.139833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitalesmunicipalespooopo_1`).
[^metadata]: Metadatos de geonode:capitalesmunicipalespooopo_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitalesmunicipalespooopo_1/datapackage.json`).
