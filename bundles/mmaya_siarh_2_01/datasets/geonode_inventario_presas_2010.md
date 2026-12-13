---
type: "Dataset"
title: "Inventario Presas"
description: "Inventario de Presas al 2010"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/metadata.json"
    title: "Metadatos de geonode:inventario_presas_2010_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inventario Presas"
    alt_label:
      - "geonode:inventario_presas_2010_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20759
      sha256: "42d1d108a475f344fb183d6880b463a6e46c49642a784e22e01606c17e83bf72"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 127006
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33471
      sha256: "aa74d41d946b2050d85eed0cdd169221f6ce576601e47d63812b7d15bffb5f86"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.7672, -21.898611, -60.6642, -16.1322]
---

# Inventario Presas

Inventario de Presas al 2010

## Ficha técnica

- **Capa original:** `geonode:inventario_presas_2010_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 287
- **Extensión WGS84:** `[-68.7672, -21.898611, -60.6642, -16.1322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inventario_presas_2010`).
[^metadata]: Metadatos de geonode:inventario_presas_2010_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inventario_presas_2010/datapackage.json`).
