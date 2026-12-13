---
type: "Dataset"
title: "Viviendas Entregadas a Sectores Vulnerables por Departamento desde 2013 al 2018 Bolivia"
description: "Información geoespacial de la cantidad de viviendas entregadas a sectores vulnerables en los 9 departamentos, durante las gestiones 2013 - 2018, se concluyó con 151.058 soluciones habitacionales, de las cuales 37.234 (25%) se destinaron a sectores vulnerables como ser: 21.306 a Madres solteras, 12.…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/metadata.json"
    title: "Metadatos de geonode:sector_vulnerable_aev_2013_2018_3fbe0f96 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Entregadas a Sectores Vulnerables por Departamento desde 2013 al 2018 Bolivia"
    alt_label:
      - "geonode:sector_vulnerable_aev_2013_2018_3fbe0f96"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2837091
      sha256: "1f562de3aa446bb7b7a4e455f991d78041ef93b783fa335bb264b4a31e489976"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084661
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 459500
      sha256: "c19815cce814f5e0ba854565fa66e9ecc77c9e54cccb054c290965dbdabfc6e7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Entregadas a Sectores Vulnerables por Departamento desde 2013 al 2018 Bolivia

Información geoespacial de la cantidad de viviendas entregadas a sectores vulnerables en los 9 departamentos, durante las gestiones 2013 - 2018, se concluyó con 151.058 soluciones habitacionales, de las cuales 37.234 (25%) se destinaron a sectores vulnerables como ser: 21.306 a Madres solteras, 12.153 Adultos mayores y 3.775 Familias con miembros con discapacidad, por departamento son: Santa Cruz con 7.173, La Paz 6.855, Chuquisaca 4.951, Tarija 4.674, Cochabamba 4.187, Beni 2.849, Potosí 2.760, Oruro 2.631 y Pando 1.154, esta política mejoro su calidad de vida de la población vulnerable. Dato de la Agencia Estatal de Vivienda a diciembre 2018.

## Ficha técnica

- **Capa original:** `geonode:sector_vulnerable_aev_2013_2018_3fbe0f96`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sector_vulnerable_aev_2013_2018_3fbe0f96`).
[^metadata]: Metadatos de geonode:sector_vulnerable_aev_2013_2018_3fbe0f96 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sector_vulnerable_aev_2013_2018_3fbe0f96/datapackage.json`).
