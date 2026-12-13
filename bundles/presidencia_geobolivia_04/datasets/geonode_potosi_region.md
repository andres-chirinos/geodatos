---
type: "Dataset"
title: "Regiones del Departamento de Potosí_ Bolivia 2018"
description: "El mapa muestra las 4 regiones del Departamento de Potosí que son: Norte, Centro, Sur y Sudoeste, conformado por 40 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes espec…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potosi_region)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/metadata.json"
    title: "Metadatos de geonode:potosi_region en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Potosí_ Bolivia 2018"
    alt_label:
      - "geonode:potosi_region"
      - "geodatosbolivia_presidencia_geobolivia_geonode_potosi_region"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 930405
      sha256: "c182871111f4daae7ca5eaffede7b8d055d1b6b1068151d3a9722975a05ffea6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1893674
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 102641
      sha256: "b974c121f2f700be1cf9e3d5aa3020282cda46c92529c01d9f2463b546230eb2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.773873, -22.906568, -64.714387, -17.807111]
---

# Regiones del Departamento de Potosí_ Bolivia 2018

El mapa muestra las 4 regiones del Departamento de Potosí que son: Norte, Centro, Sur y Sudoeste, conformado por 40 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Dato obtenido de la Asociación de Municipalidades de Potosi (AMDEPO) a julio del 2018.

## Ficha técnica

- **Capa original:** `geonode:potosi_region`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_potosi_region`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.773873, -22.906568, -64.714387, -17.807111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potosi_region) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potosi_region`).
[^metadata]: Metadatos de geonode:potosi_region en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potosi_region/datapackage.json`).
