---
type: "Dataset"
title: "Área Protegida \"Corazón de Jesús\" D-1 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Corazón de Jesús\" D-1, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el objetivo de garantizar su conservación, sus particularidades y riquezas medioambientales y culturales, consideradas como patrimonio de los orureñas…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/metadata.json"
    title: "Metadatos de geonode:mmaya_corazon_de_jesus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Corazón de Jesús\" D-1 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_corazon_de_jesus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2119
      sha256: "238c86f4065a4f9470eb336ec48ad4de609888530d6a812c5c01eb255fcb9a83"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 600
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16721
      sha256: "0829cf15f2f30fe5d0cb5ae61cd2d2d485d3a7fa37da9526bf89226b205698e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.115245, -17.963074, -67.1149, -17.962773]
---

# Área Protegida "Corazón de Jesús" D-1 - GAM Oruro

Información Geográfica del Área Protegida "Corazón de Jesús" D-1, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el objetivo de garantizar su conservación, sus particularidades y riquezas medioambientales y culturales, consideradas como patrimonio de los orureñas y orureños.

## Ficha técnica

- **Capa original:** `geonode:mmaya_corazon_de_jesus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.115245, -17.963074, -67.1149, -17.962773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_corazon_de_jesus`).
[^metadata]: Metadatos de geonode:mmaya_corazon_de_jesus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_corazon_de_jesus/datapackage.json`).
