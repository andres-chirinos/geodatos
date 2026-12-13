---
type: "Dataset"
title: "Área protegida \"Cerro San Pedro\" D-2 - GAM Oruro"
description: "Información Geográfica del Área protegida \"Cerro San Pedro\" D-2 - GAM Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Garantiza su conservación como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y ri…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/metadata.json"
    title: "Metadatos de geonode:mmaya_cerro_san_pedro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área protegida \"Cerro San Pedro\" D-2 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_cerro_san_pedro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3042
      sha256: "3e2d218fcee9d6d59d18a6e610aae39dc2181b4f28de2067ff6d9b0afd744c62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 799
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17104
      sha256: "68ce3f6e281ff989e30973e5ae32d744ea70cda129ae3233b455ff7765b41082"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.131331, -17.942264, -67.119558, -17.931899]
---

# Área protegida "Cerro San Pedro" D-2 - GAM Oruro

Información Geográfica del Área protegida "Cerro San Pedro" D-2 - GAM Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Garantiza su conservación como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas medioambientales y culturales, son consideradas como patrimonios de las orureñas y orureños, siendo su denominación y ubicación georreferencial bajo el Sistema WGS-84.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerro_san_pedro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.131331, -17.942264, -67.119558, -17.931899]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerro_san_pedro`).
[^metadata]: Metadatos de geonode:mmaya_cerro_san_pedro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerro_san_pedro/datapackage.json`).
