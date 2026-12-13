---
type: "Dataset"
title: "Organizaciones Territoriales de Base (OTB) Municipio de La Paz, Bolivia"
description: "El mapa muestra la ubicación de las diferentes organizaciones territoriales de base (OTB) que se encuentran en el municipio de Nuestra Señora de La Paz, los límites solo tienen carácter referencial. Una organización Territorial de Base es un pueblo indígena, comunidad campesina o junta vecinal lega…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/metadata.json"
    title: "Metadatos de geonode:otb_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territoriales de Base (OTB) Municipio de La Paz, Bolivia"
    alt_label:
      - "geonode:otb_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 983842
      sha256: "a4e6cbd3d1c8c70c8231bfd11a1eaaee38da01a369508866626ad95e6fbbebec"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3152442
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193300
      sha256: "b0bcd02b27dbc2f79ae61bd839f53805e9d0d0166a5af01ee885177fc29d3b27"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250525, -16.609294, -67.623637, -15.496734]
---

# Organizaciones Territoriales de Base (OTB) Municipio de La Paz, Bolivia

El mapa muestra la ubicación de las diferentes organizaciones territoriales de base (OTB) que se encuentran en el municipio de Nuestra Señora de La Paz, los límites solo tienen carácter referencial. Una organización Territorial de Base es un pueblo indígena, comunidad campesina o junta vecinal legalmente constituida para priorizar los proyectos que se desarrollan en su territorio, solicitar servicios en salud, educación e infraestructura, hacer trámites y solicitar informes de gobiernos municipales sobre el uso del dinero, así como proponer a las autoridades gubernamentales o municipales el cambio de funcionarios y representantes. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020

## Ficha técnica

- **Capa original:** `geonode:otb_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 728
- **Extensión WGS84:** `[-68.250525, -16.609294, -67.623637, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_lpz`).
[^metadata]: Metadatos de geonode:otb_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_lpz/datapackage.json`).
