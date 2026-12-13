---
type: "Dataset"
title: "CentrosDesSocial"
description: "Capa vectorial sit:centrosdesarrollosocial de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/metadata.json"
    title: "Metadatos de sit:centrosdesarrollosocial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CentrosDesSocial"
    alt_label:
      - "sit:centrosdesarrollosocial"
      - "geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18715
      sha256: "201dc5818ea79bd4c85afd0ace3a68c55cd457f3a8e84338d14b48ef2ee7135f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71317
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30483
      sha256: "8f8d3d0eb18fffda99404ed14714a5fc30b4a65eb60db5dd29fe1cdefdf15533"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170504, -16.568733, -68.043796, -16.446914]
---

# CentrosDesSocial

Capa vectorial sit:centrosdesarrollosocial de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:centrosdesarrollosocial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 131
- **Extensión WGS84:** `[-68.170504, -16.568733, -68.043796, -16.446914]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_centrosdesarrollosocial`).
[^metadata]: Metadatos de sit:centrosdesarrollosocial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_centrosdesarrollosocial/datapackage.json`).
