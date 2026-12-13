---
type: "Dataset"
title: "porcinoGranja"
description: "Capa vectorial geoData_pecuario2022:porcinogranja de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/metadata.json"
    title: "Metadatos de geoData_pecuario2022:porcinogranja en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "porcinoGranja"
    alt_label:
      - "geoData_pecuario2022:porcinogranja"
      - "geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 115783
      sha256: "3fbaf708f0c495d28fa2fe4d8875671fde5a16dc6a98423f6b4c6ba1067a9ea9"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 712622
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70851
      sha256: "f387d159829973a0582a3de7782b40c2c4cfc5f27575b1f756e59fc82b73d56d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.291659, -22.772458, -58.388562, -10.204851]
---

# porcinoGranja

Capa vectorial geoData_pecuario2022:porcinogranja de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geoData_pecuario2022:porcinogranja`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1760
- **Extensión WGS84:** `[-69.291659, -22.772458, -58.388562, -10.204851]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_geodata_pecuario2022_porcinogranja`).
[^metadata]: Metadatos de geoData_pecuario2022:porcinogranja en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/geodata_pecuario2022_porcinogranja/datapackage.json`).
