---
type: "Dataset"
title: "Presencia_Carbono_P1"
description: "Capa vectorial bolivia:Presencia_Carbono_P1 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/metadata.json"
    title: "Metadatos de bolivia:Presencia_Carbono_P1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Presencia_Carbono_P1"
    alt_label:
      - "bolivia:Presencia_Carbono_P1"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9423309
      sha256: "596482bc6fbc1b7920d6ac27bb0b10b8aa2bc0da5d2d82c118329549e6799a2b"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34866446
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5600368
      sha256: "a81ed95814b9a5e658cedf1a5c69bc4373d3e58329ebb08d8ba3c38d0f0ea511"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644129, -22.904238, -57.454434, -9.673519]
---

# Presencia_Carbono_P1

Capa vectorial bolivia:Presencia_Carbono_P1 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:Presencia_Carbono_P1`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1190
- **Extensión WGS84:** `[-69.644129, -22.904238, -57.454434, -9.673519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_presencia_carbono_p1`).
[^metadata]: Metadatos de bolivia:Presencia_Carbono_P1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_presencia_carbono_p1/datapackage.json`).
