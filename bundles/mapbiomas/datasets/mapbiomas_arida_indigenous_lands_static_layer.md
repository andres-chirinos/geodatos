---
type: "Dataset"
title: "indigenous-lands-static-layer"
description: "Capa vectorial mapbiomas-arida:indigenous-lands-static-layer de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/metadata.json"
    title: "Metadatos de mapbiomas-arida:indigenous-lands-static-layer en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous-lands-static-layer"
    alt_label:
      - "mapbiomas-arida:indigenous-lands-static-layer"
      - "geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5728753
      sha256: "8ceea058493c5591e59ae657fa9a993e0bf41a1d55d36fdd6ab6595c88ee61e3"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29678764
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 954720
      sha256: "f612549a4fbc90cdb085cd7888d13172a0289039c71d9705996eaae52896e25b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.7252, -31.2052, -34.929, 5.2721]
---

# indigenous-lands-static-layer

Capa vectorial mapbiomas-arida:indigenous-lands-static-layer de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-arida:indigenous-lands-static-layer`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 616
- **Extensión WGS84:** `[-73.7252, -31.2052, -34.929, 5.2721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_arida_indigenous_lands_static_layer`).
[^metadata]: Metadatos de mapbiomas-arida:indigenous-lands-static-layer en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_arida_indigenous_lands_static_layer/datapackage.json`).
