---
type: "Dataset"
title: "OMVS_SW_OSM_waterway_stream_line"
description: "Capa vectorial omvs:OSM_waterway_stream_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/metadata.json"
    title: "Metadatos de omvs:OSM_waterway_stream_line en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_OSM_waterway_stream_line"
    alt_label:
      - "omvs:OSM_waterway_stream_line"
      - "geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9294565
      sha256: "1dc80b4533ecbaa890977207934aa0a20bb4563edb945168f2240bfa72138e27"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48639805
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1881641
      sha256: "70d6f0cb729a2e83954c03016c562c1d90bedff9f530d544e39dc07f48a77b9b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.508509, 10.418739, -6.379543, 17.472241]
---

# OMVS_SW_OSM_waterway_stream_line

Capa vectorial omvs:OSM_waterway_stream_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OSM_waterway_stream_line`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22517
- **Extensión WGS84:** `[-16.508509, 10.418739, -6.379543, 17.472241]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_stream_line`).
[^metadata]: Metadatos de omvs:OSM_waterway_stream_line en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_stream_line/datapackage.json`).
