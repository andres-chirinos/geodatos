---
type: "Dataset"
title: "Mapa de Áreas Protegidas Departamentales_ Bolivia 2002"
description: "Este mapa muestra la distribución geográfica de las diferentes áreas protegidas a nivel departamental que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversida…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/metadata.json"
    title: "Metadatos de geonode:aps_departamentales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Áreas Protegidas Departamentales_ Bolivia 2002"
    alt_label:
      - "geonode:aps_departamentales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 129371
      sha256: "709269bade526a4c439b5edb38032455086d5e6ed81ff709126495cfff9d13b9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 255895
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41835
      sha256: "47525d98efb0ee9b4223b04f6a02e424ce406abe91d35b6cfb00a7d76639bb3c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.898384, -58.959633, -9.667979]
---

# Mapa de Áreas Protegidas Departamentales_ Bolivia 2002

Este mapa muestra la distribución geográfica de las diferentes áreas protegidas a nivel departamental que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:aps_departamentales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.536636, -21.898384, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aps_departamentales`).
[^metadata]: Metadatos de geonode:aps_departamentales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aps_departamentales/datapackage.json`).
