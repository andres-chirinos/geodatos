---
type: "Dataset"
title: "Área Protegida \"Chusaqueri\" - GAM Oruro"
description: "Información Geográfica del Área Protegida \"Chusaqueri\" creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/metadata.json"
    title: "Metadatos de geonode:mmaya_chusaqueri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"Chusaqueri\" - GAM Oruro"
    alt_label:
      - "geonode:mmaya_chusaqueri"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2507
      sha256: "15e4d90d17a2481ba8442528950cb5b247716f08fd6400f89feba897ba011d81"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 719
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16858
      sha256: "7bdd131ad097ef3e8e405700bb04563406e31b3edb9ba92571a68edb98e4fa84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.172189, -18.017042, -67.16732, -18.007156]
---

# Área Protegida "Chusaqueri" - GAM Oruro

Información Geográfica del Área Protegida "Chusaqueri" creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, como área protegida del municipio de Oruro, zonas geográficas que, por sus características, sus particularidades y riquezas medioambientales y culturales, son consideradas como patrimonios de las orureñas y orureños, siendo su denominación y ubicación georreferencial bajo el Sistema WGS-84.

## Ficha técnica

- **Capa original:** `geonode:mmaya_chusaqueri`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.172189, -18.017042, -67.16732, -18.007156]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_chusaqueri`).
[^metadata]: Metadatos de geonode:mmaya_chusaqueri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_chusaqueri/datapackage.json`).
