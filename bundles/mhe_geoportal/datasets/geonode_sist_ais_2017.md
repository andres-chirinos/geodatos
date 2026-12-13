---
type: "Dataset"
title: "Sist_Ais_2017"
description: "Capa vectorial geonode:Sist_Ais_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/metadata.json"
    title: "Metadatos de geonode:Sist_Ais_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sist_Ais_2017"
    alt_label:
      - "geonode:Sist_Ais_2017"
      - "geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4193
      sha256: "f73fd3b5b873e836d3fdee683ad51d7514f6eb240f9f14ccc55bfc20dbed4f17"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9342
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23359
      sha256: "6d3871b9a53122afe089feb95a1f5d321a2da72234c075fa09d868faaa14c084"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.76953, -22.720919, -57.749263, -10.537381]
---

# Sist_Ais_2017

Capa vectorial geonode:Sist_Ais_2017 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Sist_Ais_2017`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-68.76953, -22.720919, -57.749263, -10.537381]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sist_ais_2017`).
[^metadata]: Metadatos de geonode:Sist_Ais_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sist_ais_2017/datapackage.json`).
