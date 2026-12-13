---
type: "Dataset"
title: "OMVS_public_Minerais"
description: "Capa vectorial omvs:OMVS_public_Minerais de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/metadata.json"
    title: "Metadatos de omvs:OMVS_public_Minerais en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_public_Minerais"
    alt_label:
      - "omvs:OMVS_public_Minerais"
      - "geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4038
      sha256: "4829b01354245d7e80ba0c7fa723f0806175e90df430b318c3f1024a5bc30225"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6353
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20799
      sha256: "45cd34d07054ed51885bdd46922829bcb054d29f03f68c0fdf438b4f078e76b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-13.937332, 12.397222, -9.74129, 16.82209]
---

# OMVS_public_Minerais

Capa vectorial omvs:OMVS_public_Minerais de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OMVS_public_Minerais`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-13.937332, 12.397222, -9.74129, 16.82209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_omvs_public_minerais`).
[^metadata]: Metadatos de omvs:OMVS_public_Minerais en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_omvs_public_minerais/datapackage.json`).
