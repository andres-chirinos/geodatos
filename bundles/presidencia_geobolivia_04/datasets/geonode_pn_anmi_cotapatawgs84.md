---
type: "Dataset"
title: "Parque Nacional y Área Natural de Manejo Integrado Cotapata"
description: "El mapa presenta información de las características del Parque Nacional y Área Natural de Manejo Integrado Cotapata. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/metadata.json"
    title: "Metadatos de geonode:pn_anmi_cotapatawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Nacional y Área Natural de Manejo Integrado Cotapata"
    alt_label:
      - "geonode:pn_anmi_cotapatawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27377
      sha256: "424d745fd2f6bff9491f092b2171c77cafd437ff80a39300a7ba6172dec8b8a0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49364
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38710
      sha256: "ffa8542ea6b231804695bed6ae199506ecc8b3535417ea00d69e4685bfe2a13d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.093651, -16.333323, -67.75013, -16.091838]
---

# Parque Nacional y Área Natural de Manejo Integrado Cotapata

El mapa presenta información de las características del Parque Nacional y Área Natural de Manejo Integrado Cotapata. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:pn_anmi_cotapatawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.093651, -16.333323, -67.75013, -16.091838]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pn_anmi_cotapatawgs84`).
[^metadata]: Metadatos de geonode:pn_anmi_cotapatawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pn_anmi_cotapatawgs84/datapackage.json`).
