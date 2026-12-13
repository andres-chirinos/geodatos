---
type: "Dataset"
title: "OMVS_UP_digues_diama_rosso"
description: "Capa vectorial omvs:OMVS_UP_digues_diama_rosso de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/metadata.json"
    title: "Metadatos de omvs:OMVS_UP_digues_diama_rosso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_UP_digues_diama_rosso"
    alt_label:
      - "omvs:OMVS_UP_digues_diama_rosso"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3718
      sha256: "629a1ca2b1d8afc72dc6c33f55500a2bd19f31088a6ecc61214d13ea6270aa1a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2053
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19174
      sha256: "b75ac245a6d3e8c44e009a2e2ae02416e2ec893381bd8ff2127db3692edae229"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.414832, 16.20526, -15.798678, 16.56553]
---

# OMVS_UP_digues_diama_rosso

Capa vectorial omvs:OMVS_UP_digues_diama_rosso de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_UP_digues_diama_rosso`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-16.414832, 16.20526, -15.798678, 16.56553]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_up_digues_diama_rosso`).
[^metadata]: Metadatos de omvs:OMVS_UP_digues_diama_rosso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_up_digues_diama_rosso/datapackage.json`).
