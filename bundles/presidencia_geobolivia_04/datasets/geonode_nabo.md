---
type: "Dataset"
title: "Producción de Nabo en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados. Pero, existe una faja…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nabo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nabo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/metadata.json"
    title: "Metadatos de geonode:nabo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Nabo en el Departamento de La Paz"
    alt_label:
      - "geonode:nabo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nabo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nabo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 874631
      sha256: "de1b9db3e1684aaf066bc0a77157e6afb93054f9733a6357be700c51320f34db"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nabo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2147825
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nabo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182663
      sha256: "5a5d8812bcd274f1c83f3a3142beda78cddf2d38fd18a1cedf55e735e4ef83af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.036635, -66.732113, -14.922]
---

# Producción de Nabo en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, Valles Cerrados, Altiplano Norte y Altiplano Central del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados. Pero, existe una faja de municipios que están distribuidos desde la zona de los Yungas del Norte (centro), Valles Cerrados (centro) hasta municipios de la zona del Altiplano Central (nor-este).

## Ficha técnica

- **Capa original:** `geonode:nabo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nabo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nabo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-69.468839, -18.036635, -66.732113, -14.922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nabo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nabo`).
[^metadata]: Metadatos de geonode:nabo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nabo/datapackage.json`).
