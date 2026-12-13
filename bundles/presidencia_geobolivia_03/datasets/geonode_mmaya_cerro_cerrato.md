---
type: "Dataset"
title: "Área Protegida \"Cerro Cerrato\" D-1 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Cerro Cerrato\" D-1, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el objetivo de garantizar su conservación, sus particularidades y riquezas medioambientales y culturales, consideradas como patrimonio de los orureñas y…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/metadata.json"
    title: "Metadatos de geonode:mmaya_cerro_cerrato en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Cerro Cerrato\" D-1 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_cerro_cerrato"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2601
      sha256: "a4facc0e797876583ad2a46b35aff227d40cbfc02f79f1d8d880e81ff555af7b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 870
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16780
      sha256: "82849e4546805b18efaa670d829dc95d21ef31850eef6c135109f6742c166872"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.116668, -17.962766, -67.115168, -17.960327]
---

# Área Protegida "Cerro Cerrato" D-1 - GAM Oruro

Información Geográfica del Área Protegida "Cerro Cerrato" D-1, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el objetivo de garantizar su conservación, sus particularidades y riquezas medioambientales y culturales, consideradas como patrimonio de los orureñas y orureños.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerro_cerrato`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.116668, -17.962766, -67.115168, -17.960327]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_cerrato`).
[^metadata]: Metadatos de geonode:mmaya_cerro_cerrato en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_cerrato/datapackage.json`).
