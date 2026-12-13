---
type: "Dataset"
title: "Área Protegida \"Arenales Tagarete\" D-3 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Arenales Tagarete\" D-3 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/metadata.json"
    title: "Metadatos de geonode:mmaya_arenalestagarete en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Arenales Tagarete\" D-3 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_arenalestagarete"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2712
      sha256: "ccb772ccca58508d02c124457d5109fb43bce7d10f46a15108370f907fc3e10e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 850
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16764
      sha256: "e3ed658111f8b927f7acd73afc63f9d7fbd5f62f5b14643ff2cbaf1781859eda"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.089704, -17.9707, -67.088306, -17.968884]
---

# Área Protegida "Arenales Tagarete" D-3 - GAM Oruro

Información Geográfica del Área Protegida "Arenales Tagarete" D-3 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas medioambientales y culturales, son consideradas como patrimonios de las orureñas y orureños, siendo su denominación y ubicación georreferencial bajo el Sistema WGS-84.

## Ficha técnica

- **Capa original:** `geonode:mmaya_arenalestagarete`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.089704, -17.9707, -67.088306, -17.968884]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalestagarete`).
[^metadata]: Metadatos de geonode:mmaya_arenalestagarete en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalestagarete/datapackage.json`).
