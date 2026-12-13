---
type: "Dataset"
title: "Mapa de amenaza de inundación 2011"
description: "El presente mapa relaciona las condiciones de exceso de precipitacióncon las caracteristicas fisiográficas del terreno definiendo la amenaza de inundación en el país. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos de referencia de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/metadata.json"
    title: "Metadatos de geonode:ucr_inundacion_sinsaat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de inundación 2011"
    alt_label:
      - "geonode:ucr_inundacion_sinsaat"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 248432
      sha256: "6e1124176a623c879b951fa3c6325172c143a2b31b277b1499ad638a44ec232f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 482283
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 91835
      sha256: "ea2ee339a49219251a99027c6396ac05d894c153a1a2ae616a6656d2617dd441"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.377541, -22.880172, -57.883993, -9.669644]
---

# Mapa de amenaza de inundación 2011

El presente mapa relaciona las condiciones de exceso de precipitacióncon las caracteristicas fisiográficas del terreno definiendo la amenaza de inundación en el país. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos de referencia del Sistema Nacional de Seguridad Alimentaria  Alerta Temprana - SINSAAT del año 2002, amenaza de inundación del año 2004 de la Unidad de Ordenamiento territorial e imágenes MODIS del periodo 2008-2011 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_inundacion_sinsaat`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.377541, -22.880172, -57.883993, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_inundacion_sinsaat`).
[^metadata]: Metadatos de geonode:ucr_inundacion_sinsaat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_inundacion_sinsaat/datapackage.json`).
