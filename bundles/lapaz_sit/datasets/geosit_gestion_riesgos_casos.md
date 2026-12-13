---
type: "Dataset"
title: "gestion_riesgos_casos"
description: "Capa vectorial geosit:gestion_riesgos_casos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/metadata.json"
    title: "Metadatos de geosit:gestion_riesgos_casos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gestion_riesgos_casos"
    alt_label:
      - "geosit:gestion_riesgos_casos"
      - "geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2716
      sha256: "5773599d241e89c2e12bc2f47cd799875eed33985e9e57c7fdb2ccb630c62277"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2080
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17798
      sha256: "548da739f4f0e7158f9458356a99f0c67d1c8847f1f4c5ee03005013789f05fe"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.122756, -16.547526, -68.074133, -16.484379]
---

# gestion_riesgos_casos

Capa vectorial geosit:gestion_riesgos_casos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:gestion_riesgos_casos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos`](https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.122756, -16.547526, -68.074133, -16.484379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_gestion_riesgos_casos`).
[^metadata]: Metadatos de geosit:gestion_riesgos_casos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_gestion_riesgos_casos/datapackage.json`).
