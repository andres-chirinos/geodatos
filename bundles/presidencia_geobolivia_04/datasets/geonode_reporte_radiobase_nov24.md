---
type: "Dataset"
title: "Reporte de Radiobases_ 2024"
description: "Información geográfica de la distribución espacial de estaciones base de las empresas telefónicas: COMTECO, ENTEL S.A., NUEVATEL Y TELECEL S.A. en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información en…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/metadata.json"
    title: "Metadatos de geonode:reporte_radiobase_nov24 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reporte de Radiobases_ 2024"
    alt_label:
      - "geonode:reporte_radiobase_nov24"
      - "geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 870580
      sha256: "2f4042578f1433746a6bed439677ebce8323c3e70744a90e32bc918cda9abe21"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10245352
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241492
      sha256: "3802b64ae15b2662d98924a027fd62014b1cf292b9f3b382ef65cd31eb6382b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.558806, -22.74006, -57.710529, -10.056955]
---

# Reporte de Radiobases_ 2024

Información geográfica de la distribución espacial de estaciones base de las empresas telefónicas: COMTECO, ENTEL S.A., NUEVATEL Y TELECEL S.A. en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monitorear la comunicación de los usuarios.  Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte en el año 2024.

## Ficha técnica

- **Capa original:** `geonode:reporte_radiobase_nov24`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20455
- **Extensión WGS84:** `[-69.558806, -22.74006, -57.710529, -10.056955]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobase_nov24`).
[^metadata]: Metadatos de geonode:reporte_radiobase_nov24 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobase_nov24/datapackage.json`).
