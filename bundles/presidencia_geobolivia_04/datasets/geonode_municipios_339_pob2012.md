---
type: "Dataset"
title: "Población por Municipios Según Censo 2012"
description: "El Mapa de muestra datos de población por ,municipio en base a los datos resultantes del Censo 2012, relizado por el Instituto Nacional de Estadística (INE). Elaborado por el Área de Cartografía del Instituto de Estadística Nacional (INE),en año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/metadata.json"
    title: "Metadatos de geonode:municipios_339_pob2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población por Municipios Según Censo 2012"
    alt_label:
      - "geonode:municipios_339_pob2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10323038
      sha256: "604449015d29b4cba57ec2f002bfb89d19db8f170f65d55953ad92c309e3c09d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27148116
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1890399
      sha256: "17cef5148b6d5ea878b865d36ac1ddef6f5fc51193fbf660ed3abcbfc137741d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Población por Municipios Según Censo 2012

El Mapa de muestra datos de población por ,municipio en base a los datos resultantes del Censo 2012, relizado por el Instituto Nacional de Estadística (INE). Elaborado por el Área de Cartografía del Instituto de Estadística Nacional (INE),en año 2012.

## Ficha técnica

- **Capa original:** `geonode:municipios_339_pob2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_339_pob2012`).
[^metadata]: Metadatos de geonode:municipios_339_pob2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_339_pob2012/datapackage.json`).
