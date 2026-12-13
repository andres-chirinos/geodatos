---
type: "Dataset"
title: "Mapa del Valle de las Animas en el Municipio de La Paz"
description: "El Valle de la Luna es una sección donde la erosión ha consumido la parte superior de una montaña. No siendo el suelo sólido, arcilla en vez de roca, con el transcurso de los siglos los elementos han creado una obra de arte algo diferente. Es como un desierto de estalagmitas. Es igual a otra zona d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/metadata.json"
    title: "Metadatos de geonode:valle_de_animaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Valle de las Animas en el Municipio de La Paz"
    alt_label:
      - "geonode:valle_de_animaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43707
      sha256: "7c33c389216e8d89c23f64f8efe243123d5e0917ae71a1907d2325c9a7042329"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80734
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23879
      sha256: "3b37697e70fe5184f9867295b717fdbb68aa792109fd68377856bc1c90f28b1f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.045691, -16.545838, -68.007087, -16.502157]
---

# Mapa del Valle de las Animas en el Municipio de La Paz

El Valle de la Luna es una sección donde la erosión ha consumido la parte superior de una montaña. No siendo el suelo sólido, arcilla en vez de roca, con el transcurso de los siglos los elementos han creado una obra de arte algo diferente. Es como un desierto de estalagmitas. Es igual a otra zona de La Paz, conocida como el Valle de las Ánimas. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:valle_de_animaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.045691, -16.545838, -68.007087, -16.502157]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_valle_de_animaswgs84`).
[^metadata]: Metadatos de geonode:valle_de_animaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_valle_de_animaswgs84/datapackage.json`).
