---
type: "Dataset"
title: "Proyectos financiados por el Fondo Nacional de Desarrollo Regional, 2012"
description: "El mapa muestra la distribución de proyectos de desarrollo productivo y social enmarcados en la Bolivia Digna y Productiva del Plan Nacional de Desarrollo (PND). Establece una diferencia entre proyectos en ejecución y proyectos en cierre, de acuerdo a datos del Fondo Nacional de Desarrollo hasta el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/metadata.json"
    title: "Metadatos de geonode:proyectos2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos financiados por el Fondo Nacional de Desarrollo Regional, 2012"
    alt_label:
      - "geonode:proyectos2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14250
      sha256: "7a59ba6f488ab359a37ac91908b05fa3870e56432dd8dbc8beb4c5a440a1ecbb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49944
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31483
      sha256: "7f5710ae2c7c9c91f4df0207782849cfffc62799ae8b6eded29eef34a34371e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192839, -21.695539, -57.797694, -10.828336]
---

# Proyectos financiados por el Fondo Nacional de Desarrollo Regional, 2012

El mapa muestra la distribución de proyectos de desarrollo productivo y social enmarcados en la Bolivia Digna y  Productiva del Plan Nacional de Desarrollo (PND).  Establece una diferencia entre proyectos en ejecución y  proyectos en cierre, de acuerdo a datos del Fondo Nacional de Desarrollo hasta el año 2012.

## Ficha técnica

- **Capa original:** `geonode:proyectos2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.192839, -21.695539, -57.797694, -10.828336]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos2012`).
[^metadata]: Metadatos de geonode:proyectos2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos2012/datapackage.json`).
