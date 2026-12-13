---
type: "Dataset"
title: "Limites Provincias del Estado Plurinacional de Bolivia"
description: "Cobertura que muestra los limites de las Provincias en Estado Plurinacional de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/metadata.json"
    title: "Metadatos de geonode:limite_provincias_2018_wgs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limites Provincias del Estado Plurinacional de Bolivia"
    alt_label:
      - "geonode:limite_provincias_2018_wgs"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5025151
      sha256: "e7653adae465f273d77de1acf53cc8590acb2b439b4178562923220bb1bada04"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16412995
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 830483
      sha256: "4f528a08b0292d8e71c1412144decfeea12f5fe9be6a1bb714223144fcad7fea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Limites Provincias del Estado Plurinacional de Bolivia

Cobertura que muestra los limites de las Provincias en Estado Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:limite_provincias_2018_wgs`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 213
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_provincias_2018_wgs`).
[^metadata]: Metadatos de geonode:limite_provincias_2018_wgs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_provincias_2018_wgs/datapackage.json`).
