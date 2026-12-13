---
type: "Dataset"
title: "Plan Director Cuenca Río Azero – Geología"
description: "PDCRA (Plan Director Cuenca Río Grande). Nuestra la unidades geológicas, elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia (ZONISIG) de la Unidad de Ordenamiento Territorial, en el año 2000 a escala 1…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/metadata.json"
    title: "Metadatos de geonode:azero_geologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero – Geología"
    alt_label:
      - "geonode:azero_geologia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 219429
      sha256: "1c91a33e34cdffdf195c91241fbec83fd1f4ede90c6d84973fc81a775654289b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 572815
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98162
      sha256: "a89a3bb46147c89e195ababf99a5361e3da375ead61f81fea6d401741e01542a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero – Geología

PDCRA (Plan Director Cuenca Río Grande). Nuestra la unidades geológicas, elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia (ZONISIG) de la Unidad de Ordenamiento Territorial, en el año 2000 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:azero_geologia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_geologia`).
[^metadata]: Metadatos de geonode:azero_geologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_geologia/datapackage.json`).
