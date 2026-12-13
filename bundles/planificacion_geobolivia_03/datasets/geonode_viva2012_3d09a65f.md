---
type: "Dataset"
title: "Radio bases de telefonía móvil de la Empresa NUEVATEL (2012)"
description: "Información geoespacial de estaciones base de la empresa telefónica NUEVATEL (servicio móvil de VIVA) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y co…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/metadata.json"
    title: "Metadatos de geonode:viva2012_3d09a65f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radio bases de telefonía móvil de la Empresa NUEVATEL (2012)"
    alt_label:
      - "geonode:viva2012_3d09a65f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56743
      sha256: "be5ab9d676cd107d2a24092854f659917786b6146265c117075f0e45349b78db"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 296537
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39765
      sha256: "de6c062eaba2881f0e8830e52e4f68f70f1f2e55f6c499bcd92167a3b35763eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.085694, -22.733611, -57.720806, -10.818417]
---

# Radio bases de telefonía móvil de la Empresa NUEVATEL (2012)

Información geoespacial de estaciones base de la empresa telefónica NUEVATEL (servicio móvil de VIVA) en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monitorear la comunicación de los usuarios. Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:viva2012_3d09a65f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 574
- **Extensión WGS84:** `[-69.085694, -22.733611, -57.720806, -10.818417]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viva2012_3d09a65f`).
[^metadata]: Metadatos de geonode:viva2012_3d09a65f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viva2012_3d09a65f/datapackage.json`).
