---
type: "Dataset"
title: "Mapa del Distrito Rural de Hampaturi en el Municipio de La Paz"
description: "El mapa presenta información espacial de la localización de comunidades ecológicas periurbanas y espacios naturales de conservacion en el distrito rural de Hampaturi en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/metadata.json"
    title: "Metadatos de geonode:distrito_rural_hampaturiwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Distrito Rural de Hampaturi en el Municipio de La Paz"
    alt_label:
      - "geonode:distrito_rural_hampaturiwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29622
      sha256: "109b56493e8208aa81761d825bf032c22b17411a0786e53a95e5412b9ec5536d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53759
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40533
      sha256: "06432ade5d014b41b624afcca410926a55197f5ce74ad9a448865b7af23beb48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.158229, -16.552534, -67.924687, -16.262527]
---

# Mapa del Distrito Rural de Hampaturi en el Municipio de La Paz

El mapa presenta información espacial de la localización de comunidades ecológicas periurbanas y espacios naturales de conservacion en el distrito rural de Hampaturi en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:distrito_rural_hampaturiwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.158229, -16.552534, -67.924687, -16.262527]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_rural_hampaturiwgs84`).
[^metadata]: Metadatos de geonode:distrito_rural_hampaturiwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_rural_hampaturiwgs84/datapackage.json`).
