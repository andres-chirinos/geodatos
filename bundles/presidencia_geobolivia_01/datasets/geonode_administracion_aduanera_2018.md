---
type: "Dataset"
title: "Mapa de Administraciones Aduaneras_ Bolivia 2018"
description: "El mapa muestra los 62 puntos de administración aduanera, dentro y fuera del territorio nacional, la Aduana Nacional de Bolivia tiene como objetivo: Controlar el tránsito de las mercaderías de y hacia Bolivia, en aplicación de los regímenes aduaneros generales y especiales, haciendo cumplir la norm…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/metadata.json"
    title: "Metadatos de geonode:administracion_aduanera_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Administraciones Aduaneras_ Bolivia 2018"
    alt_label:
      - "geonode:administracion_aduanera_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11175
      sha256: "e27d676d2f2d73655249b7b73660ead507a5d3b16204a89eebbecb214b222f49"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26821
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25504
      sha256: "de01611b86ab56813bd72bcf0257100cc0bf28d60e2ed0ccdca269dde302eaf3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.09864, -22.73151, -57.68706, -10.80818]
---

# Mapa de Administraciones Aduaneras_ Bolivia 2018

El mapa muestra los 62 puntos de administración aduanera, dentro y fuera del territorio nacional, la Aduana Nacional de Bolivia tiene como objetivo: Controlar el tránsito de las mercaderías de y hacia Bolivia, en aplicación de los regímenes aduaneros generales y especiales, haciendo cumplir la normativa legal y los procedimientos operativos. La función principal es de: Registrar, Coordinar, Controlar y Fiscalizar las operaciones de comercio exterior y tránsito de mercancía que tienen los porteadores internacionales de carga desde y hacia Bolivia. Esta información obtenida de la Aduana Nacional y actualizada a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:administracion_aduanera_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-72.09864, -22.73151, -57.68706, -10.80818]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_administracion_aduanera_2018`).
[^metadata]: Metadatos de geonode:administracion_aduanera_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_administracion_aduanera_2018/datapackage.json`).
