---
type: "Dataset"
title: "departamento"
description: "Capa vectorial rural:departamento de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "cobija_siscat"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_rural_departamento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_rural_departamento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/metadata.json"
    title: "Metadatos de rural:departamento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departamento"
    alt_label:
      - "rural:departamento"
      - "geodatosbolivia_cobija_siscat_rural_departamento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_rural_departamento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 166632
      sha256: "332101a0f67804fdc100ec29fc1306cf2b6926cb549c2444ccac0441fe0cda18"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_rural_departamento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 418495
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_rural_departamento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51026
      sha256: "92cf49f5e11e7e9451c6e3d2cfc431f3f54df0845f1e99c3659ba9935673db0d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/cobija_siscat.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -12.49844, -65.28681, -9.669633]
---

# departamento

Capa vectorial rural:departamento de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `rural:departamento`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_rural_departamento`](https://archive.org/details/geodatosbolivia_cobija_siscat_rural_departamento)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.574748, -12.49844, -65.28681, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_rural_departamento) (`https://archive.org/details/geodatosbolivia_cobija_siscat_rural_departamento`).
[^metadata]: Metadatos de rural:departamento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/rural_departamento/datapackage.json`).
