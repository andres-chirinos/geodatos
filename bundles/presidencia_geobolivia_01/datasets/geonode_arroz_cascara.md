---
type: "Dataset"
title: "Producción de Arroz con Cáscara en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica los municipios de la zona de la Amazonia, seguido por la zona centro y norte de la zona de los Yungas del Norte. De l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/metadata.json"
    title: "Metadatos de geonode:arroz_cascara en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Arroz con Cáscara en el Departamento de La Paz"
    alt_label:
      - "geonode:arroz_cascara"
      - "geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 651417
      sha256: "00060c39d5dd36eb0c2a0210323c5cbc1de855dfddc23522d98624f799562814"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1493068
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100875
      sha256: "466184234181c69cc453734325bb214c9121a77d71ceba674ecc3f93cde9cd79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -11.849681]
---

# Producción de Arroz con Cáscara en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia y la zona de los Yungas del Norte del Departamento. La zona de mayor producción potencial se ubica los municipios de la zona de la Amazonia, seguido por la zona centro y norte de la zona de los Yungas del Norte. De los 17 municipios productores de arroz, 8 sobresalen en la producción, haciendo el 93% de la producción (Teoponte, Guanay, San buenaventura, Alto Beni, Ixiamas, Apolo, Palos Blancos, Mapiri).

## Ficha técnica

- **Capa original:** `geonode:arroz_cascara`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_arroz_cascara`).
[^metadata]: Metadatos de geonode:arroz_cascara en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_arroz_cascara/datapackage.json`).
