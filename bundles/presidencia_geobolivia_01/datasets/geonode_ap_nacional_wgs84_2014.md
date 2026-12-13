---
type: "Dataset"
title: "Mapa de áreas protegidas nacionales_ Bolivia 2014"
description: "Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional, delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estad…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/metadata.json"
    title: "Metadatos de geonode:ap_nacional_wgs84_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas nacionales_ Bolivia 2014"
    alt_label:
      - "geonode:ap_nacional_wgs84_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 547890
      sha256: "909b85a4710a35886f0938bb93eefafa23adc62d78b6f06ff28470f62b671420"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1236562
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 96938
      sha256: "aa75f606b9f8c8ddffb11334c83754d20fc0a32af783a4f493910f4ad89f2df1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Mapa de áreas protegidas nacionales_ Bolivia 2014

Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional, delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos actualizados al año 2014 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:ap_nacional_wgs84_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_nacional_wgs84_2014`).
[^metadata]: Metadatos de geonode:ap_nacional_wgs84_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_nacional_wgs84_2014/datapackage.json`).
