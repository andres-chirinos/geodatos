---
type: "Dataset"
title: "Mapa de zonas afectadas por inundaciones en Bolivia, 2014"
description: "El mapa de Inundación 2014, refleja las áreas de inundaciones provocadas por el desborde de los ríos que afluyen al eje conformado por los ríos Mamoré, Madera, Beni, Iténez y sus afluentes; Siendo los departamentos con mayor afectación Beni, Norte del departamento de La Paz y Norte del departamento…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/metadata.json"
    title: "Metadatos de geonode:inundacion2014enero_abril en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonas afectadas por inundaciones en Bolivia, 2014"
    alt_label:
      - "geonode:inundacion2014enero_abril"
      - "geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32605743
      sha256: "93f8b51f6a5213bb38887a62ab969daeec16ddf8ff7250b54b9711fde61afe4c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66422774
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2771697
      sha256: "c6cc9f76e686ff8b33216ca338d5fde021e1c9b44a8abb95092c208f11af574c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.799889, -16.451224, -62.162628, -10.951503]
---

# Mapa de zonas afectadas por inundaciones en Bolivia, 2014

El mapa de Inundación 2014, refleja las áreas de inundaciones provocadas por el desborde de los ríos que afluyen al eje conformado por los ríos Mamoré, Madera,  Beni, Iténez y sus afluentes; Siendo los departamentos con mayor afectación Beni, Norte del departamento de La Paz y Norte del departamento de Cochabamba. Se seleccionaron imágenes MODIS Terra-Aqua y LANDSAT 8, de diferentes fechas en un periodo comprendido de enero a abril del 2014. Se fusiono toda la información de las distintas fechas obteniendo un archivo general y preliminar de áreas de inundación.

## Ficha técnica

- **Capa original:** `geonode:inundacion2014enero_abril`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-67.799889, -16.451224, -62.162628, -10.951503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2014enero_abril`).
[^metadata]: Metadatos de geonode:inundacion2014enero_abril en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2014enero_abril/datapackage.json`).
