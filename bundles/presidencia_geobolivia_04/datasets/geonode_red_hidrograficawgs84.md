---
type: "Dataset"
title: "Mapa de la Red Hidrográfica del Municipio de La Paz"
description: "El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Rio Beni, que nace en los nevados del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/metadata.json"
    title: "Metadatos de geonode:red_hidrograficawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Red Hidrográfica del Municipio de La Paz"
    alt_label:
      - "geonode:red_hidrograficawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 282867
      sha256: "61c190c0e9820f8ff7ba6db71c429cc834ba14a0dc40681ac4edc79d2945b9cb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 682332
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125500
      sha256: "218f71e071fc5391f69520ecb651a21355571f98fcaff90208f49d2a0d044351"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168041, -16.648804, -68.015635, -16.431858]
---

# Mapa de la Red Hidrográfica del Municipio de La Paz

El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Rio Beni, que nace en los nevados del Chacaltaya con el nombre de Choqueyapu; y en la medida que desciende se los conoce con el nombre de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:red_hidrograficawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 480
- **Extensión WGS84:** `[-68.168041, -16.648804, -68.015635, -16.431858]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrograficawgs84`).
[^metadata]: Metadatos de geonode:red_hidrograficawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrograficawgs84/datapackage.json`).
