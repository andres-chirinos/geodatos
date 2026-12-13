---
type: "Dataset"
title: "sigef"
description: "Capa vectorial mapbiomas-layers:sigef de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_sigef)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/metadata.json"
    title: "Metadatos de mapbiomas-layers:sigef en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sigef"
    alt_label:
      - "mapbiomas-layers:sigef"
      - "geodatosbolivia_mapbiomas_mapbiomas_layers_sigef"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179220600
      sha256: "4458c6de2b4fae0a7e2296c77db45f74a4e46e9586f7bd66f1e75c10e89fefa1"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1141584097
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53581150
      sha256: "4c4ca571cbef044b8353a3d18296880015f07da8062ec64a50a2ce673cb33784"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.513, -33.7322, -34.8029, 4.3936]
---

# sigef

Capa vectorial mapbiomas-layers:sigef de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-layers:sigef`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_layers_sigef`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 611242
- **Extensión WGS84:** `[-73.513, -33.7322, -34.8029, 4.3936]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_layers_sigef) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_layers_sigef`).
[^metadata]: Metadatos de mapbiomas-layers:sigef en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_layers_sigef/datapackage.json`).
