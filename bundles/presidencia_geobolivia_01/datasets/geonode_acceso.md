---
type: "Dataset"
title: "Mapa de Accesibilidad de la cuenca del altiplano del departamento de La Paz, 1998"
description: "La accesibilidad transitabilidad desplazamiento es el grado en el que todas las personas pueden visitar un lugar o acceder a un servicio ya que la movilidad de poder desplazarnos de un lugar a otro es esencial para toda persona y en ese sentido, este mapa temático muestra las características de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acceso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_acceso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/metadata.json"
    title: "Metadatos de geonode:acceso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Accesibilidad de la cuenca del altiplano del departamento de La Paz, 1998"
    alt_label:
      - "geonode:acceso"
      - "geodatosbolivia_presidencia_geobolivia_geonode_acceso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acceso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176268
      sha256: "c8bfd8bc207489cfe87599fbc08e2acedd1a24980400571510874edc08e88477"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acceso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 501302
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_acceso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135529
      sha256: "d68f7763b4e8707be1dc560c2d805968b8e56c98fdedadcc695c74fdfcc89bf7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643947, -18.059989, -67.461333, -14.655476]
---

# Mapa de Accesibilidad de la cuenca del altiplano del departamento de La Paz, 1998

La accesibilidad transitabilidad desplazamiento es el grado en el que todas las personas pueden visitar un lugar o acceder a un servicio ya que la movilidad de poder desplazarnos de un lugar a otro es esencial para toda persona y en ese sentido, este mapa temático muestra las características de la accesibilidad geográfica a través de sus medios de transporte ( carreteras ferroviarias lacustre aéreo etc ), además de la cobertura de telecomunicaciones.  Este análisis de movilidad  fue realizado en función a cuatro categorías por el tiempo de acceso a distintas áreas del altiplano del departamento de La Paz. Elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y la Red de Sistema de Información Geográfica en Bolivia – ZONISIG, en el año 1998 a escala 1:25000

## Ficha técnica

- **Capa original:** `geonode:acceso`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_acceso`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acceso)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 150
- **Extensión WGS84:** `[-69.643947, -18.059989, -67.461333, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_acceso) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_acceso`).
[^metadata]: Metadatos de geonode:acceso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_acceso/datapackage.json`).
