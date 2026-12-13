---
type: "Dataset"
title: "OMVS_ENV_SDAGE_Enjeux_EP"
description: "Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_EP de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_EP en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_SDAGE_Enjeux_EP"
    alt_label:
      - "omvs:OMVS_ENV_SDAGE_Enjeux_EP"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6264
      sha256: "85038c65943dcb6634a3ae9871f081f7b39389c0353b80f37cee32dc1fe054ab"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7685
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28538
      sha256: "437dbd48750a785f5378fc87d37518b043c0eef5da113e7589a808eaf9c614b3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.53218, 9.91701, -9.374283, 16.796991]
---

# OMVS_ENV_SDAGE_Enjeux_EP

Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_EP de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_SDAGE_Enjeux_EP`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-16.53218, 9.91701, -9.374283, 16.796991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_ep`).
[^metadata]: Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_EP en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_ep/datapackage.json`).
