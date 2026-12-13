---
type: "Dataset"
title: "OMVS_ENV_SDAGE_Enjeux_Vegetation"
description: "Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/metadata.json"
    title: "Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_ENV_SDAGE_Enjeux_Vegetation"
    alt_label:
      - "omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8368
      sha256: "0c816a55213fd268261dae369b04078af69f06d853dc7fe6ac67b5e7822fa824"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11696
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37228
      sha256: "75fd923be6bd3bc28ef5b9ecee6b0082e4a5936ed35dc03a1f1e5d2ad9a12a0f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.53218, 9.985579, -8.367592, 17.34038]
---

# OMVS_ENV_SDAGE_Enjeux_Vegetation

Capa vectorial omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-16.53218, 9.985579, -8.367592, 17.34038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_env_sdage_enjeux_vegetation`).
[^metadata]: Metadatos de omvs:OMVS_ENV_SDAGE_Enjeux_Vegetation en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_env_sdage_enjeux_vegetation/datapackage.json`).
